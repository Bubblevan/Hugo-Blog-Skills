#!/usr/bin/env python3
"""Deterministic preflight and minimal assembly for an approved Hugo draft."""

from __future__ import annotations

import hashlib
import json
import re
import argparse
from dataclasses import dataclass
from pathlib import Path


CLAIM_STATES = {"verified", "inferred", "chosen", "planned", "unknown"}


class DraftBlocked(ValueError):
    def __init__(self, code: str, detail: str) -> None:
        super().__init__(detail)
        self.code = code
        self.detail = detail


@dataclass(frozen=True)
class Section:
    number: int
    title: str


@dataclass(frozen=True)
class Shape:
    sections: tuple[Section, ...]
    evidence_states: dict[str, str]
    snapshot: dict[str, str]


@dataclass(frozen=True)
class Beat:
    number: int
    title: str
    status: str
    narrative: str
    evidence_states: dict[str, str]


def _section(text: str, heading: str) -> str:
    match = re.search(
        rf"^## {re.escape(heading)}\s*$([\s\S]*?)(?=^## |\Z)",
        text,
        re.MULTILINE,
    )
    return match.group(1) if match else ""


def _snapshot(shape_text: str) -> dict[str, str]:
    section = _section(shape_text, "Source snapshot")
    rows = re.findall(r"^\|\s*([^|]+?)\s*\|\s*([0-9a-fA-F]{64})\s*\|", section, re.MULTILINE)
    manifest = {path.strip(): digest.lower() for path, digest in rows if path.strip().lower() != "path"}
    if not manifest:
        raise DraftBlocked("BLOCKED_INVALID_SNAPSHOT", "Shape source snapshot is empty or malformed.")
    return manifest


def compute_manifest(source_root: Path) -> dict[str, str]:
    if not source_root.exists():
        raise DraftBlocked("BLOCKED_STALE_SHAPE", "Source root does not exist.")
    if source_root.is_file():
        return {source_root.name: hashlib.sha256(source_root.read_bytes()).hexdigest()}
    return {
        path.relative_to(source_root).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in sorted(source_root.rglob("*"))
        if path.is_file()
    }


def parse_shape(shape_path: Path) -> Shape:
    text = shape_path.read_text(encoding="utf-8")
    status = re.search(r"^-\s*state:\s*(\S+)", _section(text, "Status"), re.MULTILINE)
    if not status or status.group(1).lower() != "approved":
        raise DraftBlocked("BLOCKED_UNAPPROVED_SHAPE", "Shape status is not approved.")

    structure = _section(text, "Approved structure")
    headings = list(re.finditer(r"^###\s+(\d+)[.:]\s*(.+)$", structure, re.MULTILINE))
    sections = tuple(Section(int(item.group(1)), item.group(2).strip()) for item in headings)
    if [section.number for section in sections] != list(range(1, len(sections) + 1)):
        raise DraftBlocked("BLOCKED_INVALID_SHAPE", "Shape section numbers are not contiguous and ordered.")

    evidence_section = _section(text, "Evidence ledger")
    evidence_states = {
        claim_id: state.lower()
        for claim_id, state in re.findall(
            r"^\|\s*(C\d+)\s*\|\s*[^|]+\|\s*(verified|inferred|chosen|planned|unknown)\s*\|",
            evidence_section,
            re.MULTILINE | re.IGNORECASE,
        )
    }
    referenced_ids = set(re.findall(r"\bC\d+\b", structure))
    missing_ids = sorted(referenced_ids - set(evidence_states))
    if missing_ids:
        raise DraftBlocked(
            "BLOCKED_MISSING_EVIDENCE",
            "Shape sections reference claims missing from the Evidence ledger: "
            + ", ".join(missing_ids),
        )
    return Shape(sections, evidence_states, _snapshot(text))


def _beat_blocks(text: str) -> list[tuple[int, str, str]]:
    headings = list(re.finditer(r"^## Beat\s+(\d+):\s*(.+)$", text, re.MULTILINE))
    return [
        (int(item.group(1)), item.group(2).strip(), text[item.end() : headings[index + 1].start() if index + 1 < len(headings) else len(text)])
        for index, item in enumerate(headings)
    ]


def parse_beats(beats_path: Path) -> tuple[Beat, ...]:
    text = beats_path.read_text(encoding="utf-8")
    beats: list[Beat] = []
    for number, title, body in _beat_blocks(text):
        status = "done" if re.search(r"^-\s*\[x\]\s*done\s*$", body, re.MULTILINE | re.IGNORECASE) else "ready_for_review" if re.search(r"^-\s*\[ \]\s*ready_for_review\s*$", body, re.MULTILINE) else "unknown"
        narrative_match = re.search(r"^### Narrative\s*$([\s\S]*?)(?=^### |\Z)", body, re.MULTILINE)
        narrative = narrative_match.group(1).strip() if narrative_match else ""
        evidence_match = re.search(r"^### Evidence references\s*$([\s\S]*?)(?=^### |\Z)", body, re.MULTILINE)
        evidence_body = evidence_match.group(1) if evidence_match else ""
        evidence_states = {
            claim_id: state.lower()
            for claim_id, state in re.findall(
                r"^\|\s*(C\d+)\s*\|\s*(verified|inferred|chosen|planned|unknown)\s*\|",
                evidence_body,
                re.MULTILINE | re.IGNORECASE,
            )
        }
        beats.append(Beat(number, title, status, narrative, evidence_states))
    return tuple(beats)


def parse_config(config_path: Path) -> dict[str, str]:
    text = config_path.read_text(encoding="utf-8")
    values: dict[str, str] = {}
    for line in text.splitlines():
        match = re.match(r"^-\s*`([^`]+)`:\s*`?([^`]+?)`?\s*$", line.strip())
        if match:
            values[match.group(1)] = match.group(2).strip().strip("`")
    required = {"filename_pattern", "date_field", "status_field", "legacy_required"}
    if not required.issubset(values):
        raise DraftBlocked("BLOCKED_SCHEMA_UNRESOLVED", "blog-config.md does not resolve the required Hugo schema fields.")
    return values


def preflight(shape_path: Path, beats_path: Path, source_root: Path, config_path: Path) -> tuple[Shape, tuple[Beat, ...], dict[str, str]]:
    shape = parse_shape(shape_path)
    actual = compute_manifest(source_root)
    if actual != shape.snapshot:
        raise DraftBlocked("BLOCKED_STALE_SHAPE", "Source snapshot is stale; re-run writing-shape.")
    beats = parse_beats(beats_path)
    if len(beats) != len(shape.sections):
        raise DraftBlocked("BLOCKED_MISSING_BEAT", "Every Shape section must have exactly one Beat.")
    if [beat.number for beat in beats] != [section.number for section in shape.sections]:
        raise DraftBlocked("BLOCKED_BEAT_ORDER", "Beat order does not match Shape section order.")
    if any(beat.title != section.title for beat, section in zip(beats, shape.sections)):
        raise DraftBlocked("BLOCKED_BEAT_ORDER", "Beat titles do not match Shape section titles.")
    if any(beat.status != "done" for beat in beats):
        raise DraftBlocked("BLOCKED_INCOMPLETE_BEAT", "Every Beat must be [x] done before Draft.")
    for beat in beats:
        for claim_id, state in beat.evidence_states.items():
            if claim_id not in shape.evidence_states:
                raise DraftBlocked("BLOCKED_NEW_CLAIM_ID", f"Beat references unknown claim ID: {claim_id}")
            if shape.evidence_states[claim_id] != state:
                raise DraftBlocked("BLOCKED_EVIDENCE_STATE_UPGRADE", f"Evidence state differs for {claim_id}.")
    config = parse_config(config_path)
    return shape, beats, config


def _yaml_scalar(value: object) -> str:
    if isinstance(value, str):
        escaped = value.replace('"', '\\"')
        return f'"{escaped}"'
    if isinstance(value, list):
        return "[" + ", ".join(_yaml_scalar(item) for item in value) + "]"
    return str(value).lower() if isinstance(value, bool) else str(value)


def assemble_draft(
    shape_path: Path,
    beats_path: Path,
    source_root: Path,
    config_path: Path,
    output_path: Path,
    frontmatter: dict[str, object],
) -> dict[str, object]:
    shape, beats, config = preflight(shape_path, beats_path, source_root, config_path)
    if not frontmatter.get("title") or not frontmatter.get(config["date_field"]) or not frontmatter.get(config["status_field"]):
        raise DraftBlocked("BLOCKED_FRONTMATTER", "Approved front matter values are incomplete.")
    lines = ["---"]
    for key, value in frontmatter.items():
        lines.append(f"{key}: {_yaml_scalar(value)}")
    lines.extend(["---", ""])
    for section, beat in zip(shape.sections, beats):
        lines.extend([f"## {section.title}", "", beat.narrative, ""])
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    return {
        "created_file": str(output_path),
        "filename_pattern": config["filename_pattern"],
        "frontmatter_schema": frontmatter.get("schema", "legacy"),
        "sections": len(shape.sections),
        "evidence_ids": sorted({claim_id for beat in beats for claim_id in beat.evidence_states}),
        "preflight": "PASS",
        "checks": [
            "approved_shape",
            "fresh_source_snapshot",
            "one_completed_beat_per_section",
            "shape_beat_order_match",
            "evidence_state_inheritance",
            "hugo_schema_resolved",
        ],
        "unresolved_items": [],
        "recommended_next_skill": "blog-editor",
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate and assemble an approved Shape plus completed Beats into a Hugo draft."
    )
    parser.add_argument("shape", type=Path)
    parser.add_argument("beats", type=Path)
    parser.add_argument("source_root", type=Path)
    parser.add_argument("config", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument(
        "--frontmatter-json",
        type=Path,
        required=True,
        help="Path to a JSON object containing already-approved front matter values.",
    )
    args = parser.parse_args()
    try:
        frontmatter = json.loads(args.frontmatter_json.read_text(encoding="utf-8"))
        if not isinstance(frontmatter, dict):
            raise DraftBlocked("BLOCKED_FRONTMATTER", "Front matter JSON must contain an object.")
        report = assemble_draft(
            args.shape,
            args.beats,
            args.source_root,
            args.config,
            args.output,
            frontmatter,
        )
    except (DraftBlocked, OSError, json.JSONDecodeError) as error:
        code = error.code if isinstance(error, DraftBlocked) else "BLOCKED_INPUT"
        detail = error.detail if isinstance(error, DraftBlocked) else str(error)
        print(f"DRAFT_BLOCKED {code}: {detail}")
        return 1
    print(json.dumps({"event": "DRAFT_READY", **report}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    main()

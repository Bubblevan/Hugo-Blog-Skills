#!/usr/bin/env python3
"""Deterministic preflight and minimal assembly for an approved Hugo draft."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from dataclasses import dataclass, field, replace
from pathlib import Path


class DraftBlocked(ValueError):
    def __init__(self, code: str, detail: str) -> None:
        super().__init__(detail)
        self.code = code
        self.detail = detail


@dataclass(frozen=True)
class Beat:
    beat_id: str
    title: str
    status: str
    narrative: str
    evidence_states: dict[str, str]
    payload: dict[str, str]
    omissions: dict[str, str]
    author_anchor: str
    format: str
    required_payload: tuple[str, ...]
    teaching_obligations: tuple[str, ...] = ()
    teaching_coverage: dict[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class MacroSection:
    number: int
    title: str
    beat_ids: tuple[str, ...]
    author_anchor: str = ""


@dataclass(frozen=True)
class Shape:
    macro_sections: tuple[MacroSection, ...]
    beats: tuple[Beat, ...]
    evidence_states: dict[str, str]
    snapshot: dict[str, str]
    preservation: dict[str, tuple[int, bool]]
    author_anchors: dict[str, str]
    derivation_detail: str = ""


def _section(text: str, heading: str) -> str:
    match = re.search(rf"^## {re.escape(heading)}\s*$([\s\S]*?)(?=^## |\Z)", text, re.MULTILINE)
    return match.group(1) if match else ""


def _snapshot(shape_text: str) -> dict[str, str]:
    section = _section(shape_text, "Source snapshot")
    rows = re.findall(r"^\|\s*([^|]+?)\s*\|\s*([0-9a-fA-F]{64})\s*\|", section, re.MULTILINE)
    manifest = {path.strip(): digest.lower() for path, digest in rows if path.strip().lower() != "path"}
    if not manifest:
        raise DraftBlocked("BLOCKED_INVALID_SNAPSHOT", "Shape source snapshot is empty or malformed.")
    return manifest


def _normalise_payload_type(value: str) -> str:
    return re.sub(r"\s+", "_", value.strip().lower().replace("-", " "))


def _planned_count(value: str) -> int:
    value = value.strip()
    if value.lower() in {"", "none", "n/a", "-"}:
        return 0
    if value.isdigit():
        return int(value)
    return len([item for item in re.split(r"[,;]", value) if item.strip()])


def _preservation_plan(shape_text: str) -> dict[str, tuple[int, bool]]:
    section = _section(shape_text, "Preservation plan")
    result: dict[str, tuple[int, bool]] = {}
    for row in re.findall(r"^\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*(yes|no)\s*\|", section, re.MULTILINE | re.IGNORECASE):
        payload_type, planned, required = row
        if payload_type.strip().lower() == "type":
            continue
        result[_normalise_payload_type(payload_type)] = (_planned_count(planned), required.lower() == "yes")
    return result


def _author_anchors(shape_text: str) -> dict[str, str]:
    section = _section(shape_text, "Author anchors")
    anchors: dict[str, str] = {}
    for row in re.findall(r"^\|\s*(A\d+)\s*\|\s*[^|]+\s*\|\s*[^|]+\s*\|\s*[^|]+\s*\|\s*([^|]+?)\s*\|", section, re.MULTILINE):
        anchors[row[0]] = row[1].strip()
    return anchors


def _article_derivation_detail(shape_text: str) -> str:
    section = _section(shape_text, "Article intent")
    match = re.search(r"derivation_detail\s*:\s*(low|medium|high)", section, re.IGNORECASE)
    if match:
        return match.group(1).lower()
    if re.search(r"derivation\s+detail[^\n]*(?:high|detailed)", section, re.IGNORECASE) or re.search(r"knowledge\s+policy\s*:\s*high\b", section, re.IGNORECASE):
        return "high"
    return ""


def _teaching_obligations(value: str) -> tuple[str, ...]:
    if not value or value.strip().lower() in {"none", "n/a", "-"}:
        return ()
    allowed = {"derive", "intuition", "consequence", "worked_example"}
    result = []
    for item in re.split(r"[,;]", value):
        normalized = item.strip().lower().replace(" ", "_").replace("-", "_")
        if normalized in allowed:
            result.append(normalized)
    return tuple(dict.fromkeys(result))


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


def _parse_shape_beats(structure: str) -> tuple[MacroSection, ...]:
    macro_headings = list(re.finditer(r"^###\s+Macro Section\s+(\d+)[.:]\s*(.+)$", structure, re.MULTILINE | re.IGNORECASE))
    if macro_headings:
        macros: list[MacroSection] = []
        for index, heading in enumerate(macro_headings):
            end = macro_headings[index + 1].start() if index + 1 < len(macro_headings) else len(structure)
            body = structure[heading.end() : end]
            beat_headings = list(re.finditer(r"^####\s+Beat\s+([0-9]+(?:\.[0-9]+)?)[.:]\s*(.+)$", body, re.MULTILINE | re.IGNORECASE))
            beat_ids = tuple(beat.group(1) for beat in beat_headings)
            anchor_match = re.search(r"^-\s*author anchor:\s*([^|\n]+)", body, re.MULTILINE | re.IGNORECASE)
            anchor = anchor_match.group(1).strip() if anchor_match else ""
            if anchor.lower() in {"none", "n/a"}:
                anchor = ""
            macros.append(MacroSection(int(heading.group(1)), heading.group(2).strip(), beat_ids, anchor))
        return tuple(macros)

    legacy_headings = list(re.finditer(r"^###\s+(\d+)[.:]\s*(.+)$", structure, re.MULTILINE))
    return tuple(MacroSection(int(item.group(1)), item.group(2).strip(), (item.group(1),)) for item in legacy_headings)


def _shape_plans(shape_text: str, macros: tuple[MacroSection, ...]) -> tuple[Beat, ...]:
    structure = _section(shape_text, "Approved structure")
    plans: list[Beat] = []
    new_headings = list(re.finditer(r"^####\s+Beat\s+([0-9]+(?:\.[0-9]+)?)[.:]\s*(.+)$", structure, re.MULTILINE | re.IGNORECASE))
    if new_headings:
        macro_boundaries = [match.start() for match in re.finditer(r"^###\s+Macro Section\s+\d+[.:]", structure, re.MULTILINE | re.IGNORECASE)]
        for index, heading in enumerate(new_headings):
            following = [new_headings[index + 1].start()] if index + 1 < len(new_headings) else []
            following.extend(boundary for boundary in macro_boundaries if boundary > heading.start())
            end = min(following) if following else len(structure)
            body = structure[heading.end() : end]
            format_match = re.search(r"^-\s*format:\s*(.*)$", body, re.MULTILINE | re.IGNORECASE)
            required_match = re.search(r"^-\s*required payload:\s*(.*)$", body, re.MULTILINE | re.IGNORECASE)
            anchor_match = re.search(r"^-\s*author anchor:\s*(.*)$", body, re.MULTILINE | re.IGNORECASE)
            teaching_match = re.search(r"^-\s*teaching obligations:\s*(.*)$", body, re.MULTILINE | re.IGNORECASE)
            required = tuple(_normalise_payload_type(item) for item in re.split(r"[,;]", required_match.group(1)) if item.strip()) if required_match and required_match.group(1).strip().lower() not in {"none", "n/a"} else ()
            plans.append(Beat(
                heading.group(1), heading.group(2).strip(), "planned", "", {}, {}, {},
                anchor_match.group(1).split("|", 1)[0].strip() if anchor_match else "",
                format_match.group(1).strip().lower() if format_match else "",
                required,
                _teaching_obligations(teaching_match.group(1) if teaching_match else ""),
            ))
        return tuple(plans)

    legacy_headings = list(re.finditer(r"^###\s+(\d+)[.:]\s*(.+)$", structure, re.MULTILINE))
    for index, heading in enumerate(legacy_headings):
        end = legacy_headings[index + 1].start() if index + 1 < len(legacy_headings) else len(structure)
        body = structure[heading.end() : end]
        evidence_match = re.search(r"^-\s*evidence references:\s*(.*)$", body, re.MULTILINE | re.IGNORECASE)
        ids = tuple(sorted(set(re.findall(r"\bC\d+\b", evidence_match.group(1) if evidence_match else ""))))
        deps_match = re.search(r"^-\s*depends_on:\s*(.*)$", body, re.MULTILINE | re.IGNORECASE)
        introduces_match = re.search(r"^-\s*introduces:\s*(.*)$", body, re.MULTILINE | re.IGNORECASE)
        planned_evidence = {claim_id: "" for claim_id in ids}
        # Legacy shape plans retain only the fields needed for Draft checks.
        plans.append(Beat(heading.group(1), heading.group(2).strip(), "planned", "", planned_evidence, {}, {}, "", "", ()))
    return tuple(plans)


def parse_shape(shape_path: Path) -> Shape:
    text = shape_path.read_text(encoding="utf-8")
    status = re.search(r"^-\s*state:\s*(\S+)", _section(text, "Status"), re.MULTILINE)
    if not status or status.group(1).lower() != "approved":
        raise DraftBlocked("BLOCKED_UNAPPROVED_SHAPE", "Shape status is not approved.")
    macros = _parse_shape_beats(_section(text, "Approved structure"))
    plans = _shape_plans(text, macros)
    evidence_section = _section(text, "Evidence ledger")
    evidence_states = {
        claim_id: state.lower()
        for claim_id, state in re.findall(r"^\|\s*(C\d+)\s*\|\s*[^|]+\|\s*(verified|inferred|chosen|planned|unknown)\s*\|", evidence_section, re.MULTILINE | re.IGNORECASE)
    }
    referenced_ids = set(re.findall(r"\bC\d+\b", _section(text, "Approved structure")))
    missing_ids = sorted(referenced_ids - set(evidence_states))
    if missing_ids:
        raise DraftBlocked("BLOCKED_MISSING_EVIDENCE", "Shape sections reference claims missing from the Evidence ledger: " + ", ".join(missing_ids))
    for macro in macros:
        if macro.author_anchor:
            for index, plan in enumerate(plans):
                if plan.beat_id == macro.beat_ids[0] and not plan.author_anchor:
                    plans = plans[:index] + (replace(plan, author_anchor=macro.author_anchor),) + plans[index + 1:]
                    break
    return Shape(macros, plans, evidence_states, _snapshot(text), _preservation_plan(text), _author_anchors(text), _article_derivation_detail(text))


def _beat_blocks(text: str) -> list[tuple[str, str, str]]:
    headings = list(re.finditer(r"^#{2,3}\s+Beat\s+([0-9]+(?:\.[0-9]+)?):\s*(.+)$", text, re.MULTILINE))
    return [
        (item.group(1), item.group(2).strip(), text[item.end() : headings[index + 1].start() if index + 1 < len(headings) else len(text)])
        for index, item in enumerate(headings)
    ]


def _subsection(body: str, heading: str) -> str:
    match = re.search(rf"^###\s+{re.escape(heading)}\s*$([\s\S]*?)(?=^### |\Z)", body, re.MULTILINE | re.IGNORECASE)
    return match.group(1).strip() if match else ""


def _parse_payload(body: str) -> tuple[dict[str, str], dict[str, str], str, dict[str, str]]:
    payload: dict[str, str] = {}
    for heading in (
        "Explanation", "Equations", "Code", "Examples", "Checklist", "Self-test",
        "Derivation", "Intuition", "Consequence", "Worked example", "Source fragments",
    ):
        content = _subsection(body, heading)
        if content:
            payload[_normalise_payload_type(heading)] = content
    author = _subsection(body, "Author anchor")
    anchor_match = re.search(r"\b(A\d+)\b", author)
    omissions: dict[str, str] = {}
    omission = _subsection(body, "Omitted payload")
    if omission:
        type_match = re.search(r"^-\s*type:\s*(.+)$", omission, re.MULTILINE | re.IGNORECASE)
        reason_match = re.search(r"^-\s*reason:\s*(.+)$", omission, re.MULTILINE | re.IGNORECASE)
        if type_match and reason_match and reason_match.group(1).strip():
            omissions[_normalise_payload_type(type_match.group(1))] = reason_match.group(1).strip()
    coverage: dict[str, str] = {}
    coverage_body = _subsection(body, "Teaching coverage")
    for obligation, state in re.findall(r"^\s*-\s*(derive|intuition|consequence|worked_example)\s*:\s*(\S+)", coverage_body, re.MULTILINE | re.IGNORECASE):
        coverage[obligation.lower()] = state.lower()
    return payload, omissions, anchor_match.group(1) if anchor_match else "", coverage


def _payload_entries(beat: Beat, payload_type: str) -> list[dict[str, str]]:
    """Parse a payload into readable content plus its provenance fields."""
    raw = beat.payload.get(payload_type, "")
    if not raw:
        return []
    if payload_type == "code":
        fenced = re.findall(r"^\s*```[\s\S]*?^\s*```\s*$", raw, re.MULTILINE)
        return [{"content": item.strip(), "raw": item.strip()} for item in (fenced or [raw.strip()])]
    if payload_type == "explanation":
        return [{"content": raw.strip(), "raw": raw.strip()}]

    entries: list[dict[str, str]] = []
    current: dict[str, str] | None = None
    for line in raw.splitlines():
        marker = re.match(r"^\s*-\s+(?:(id|source):\s*(.*))$", line)
        if marker:
            if current:
                entries.append(current)
            current = {marker.group(1): marker.group(2).strip(), "raw": line.strip()}
            continue
        field = re.match(r"^\s+(source|locator|content|question|quick_answer|derivation|evidence|status|unresolved_reason):\s*(.*)$", line)
        if field and current is not None:
            current[field.group(1)] = field.group(2).strip()
            current["raw"] += "\n" + line.strip()
            continue
        if line.strip().startswith("- "):
            if current:
                entries.append(current)
            content = line.strip()[2:].strip()
            current = {"content": content, "raw": line.strip()}
            continue
        if current is not None and line.strip():
            current["content"] = (current.get("content", "") + " " + line.strip()).strip()
            current["raw"] += "\n" + line.strip()
    if current:
        entries.append(current)
    return entries or [{"content": raw.strip(), "raw": raw.strip()}]


def _entry_content(entry: dict[str, str]) -> str:
    content = entry.get("content", "").strip()
    if content:
        return content
    parts = []
    for key, label in (("question", ""), ("quick_answer", ""), ("derivation", "")):
        value = entry.get(key, "").strip()
        if value:
            parts.append(value)
    return "\n".join(parts).strip()


def _looks_like_formula(value: str) -> bool:
    return bool(re.search(r"(?:=|\\|\^|_|∑|∫|√|sqrt|softmax|RMSNorm|LayerNorm|O\(|Θ\(|→|∈|≈)", value))


def _render_equation_content(content: str) -> str:
    """Render equation payload as Markdown math without exposing payload metadata."""
    content = content.strip()
    if not content:
        return content
    display = re.fullmatch(r"\\\[([\s\S]*?)\\\]", content)
    if display:
        return "$$\n" + display.group(1).strip() + "\n$$"
    inline = re.fullmatch(r"\\\((.*?)\\\)", content)
    if inline:
        return "$" + inline.group(1).strip() + "$"
    if "$" in content:
        return content.replace(r"\[", "$$\n").replace(r"\]", "\n$$").replace(r"\(", "$").replace(r"\)", "$")
    spans = list(re.finditer(r"`([^`]+)`", content))
    if len(spans) == 1 and spans[0].span() == (0, len(content)) and _looks_like_formula(spans[0].group(1)):
        return "$$\n" + spans[0].group(1).strip() + "\n$$"
    if not spans and _looks_like_formula(content):
        return "$$\n" + content + "\n$$"
    return re.sub(r"`([^`]+)`", lambda match: "$" + match.group(1).strip() + "$", content)


def _payload_provenance(beats: tuple[Beat, ...], shape: Shape) -> list[dict[str, str]]:
    manifest: list[dict[str, str]] = []
    for beat in beats:
        for payload_type in beat.payload:
            for entry in _payload_entries(beat, payload_type):
                item = {
                    "beat": beat.beat_id,
                    "type": payload_type,
                    "id": entry.get("id", ""),
                    "source": entry.get("source", ""),
                    "locator": entry.get("locator", ""),
                    "content": _entry_content(entry),
                    "raw": entry.get("raw", ""),
                }
                for key in ("question", "quick_answer", "derivation", "evidence", "status", "unresolved_reason"):
                    if entry.get(key):
                        item[key] = entry[key]
                manifest.append(item)
        if beat.author_anchor:
            manifest.append({
                "beat": beat.beat_id,
                "type": "author_anchor",
                "id": beat.author_anchor,
                "source": "",
                "locator": "",
                "content": shape.author_anchors.get(beat.author_anchor, ""),
                "raw": beat.author_anchor,
            })
    return manifest


def parse_beats(beats_path: Path) -> tuple[Beat, ...]:
    text = beats_path.read_text(encoding="utf-8")
    beats: list[Beat] = []
    for beat_id, title, body in _beat_blocks(text):
        status = "done" if re.search(r"^-\s*\[x\]\s*done\s*$", body, re.MULTILINE | re.IGNORECASE) else "ready_for_review" if re.search(r"^-\s*\[ \]\s*ready_for_review\s*$", body, re.MULTILINE) else "unknown"
        narrative_match = re.search(r"^### Narrative\s*$([\s\S]*?)(?=^### |\Z)", body, re.MULTILINE)
        narrative = narrative_match.group(1).strip() if narrative_match else ""
        evidence_match = re.search(r"^### Evidence references\s*$([\s\S]*?)(?=^### |\Z)", body, re.MULTILINE)
        evidence_body = evidence_match.group(1) if evidence_match else ""
        evidence_states = {
            claim_id: state.lower()
            for claim_id, state in re.findall(r"^\|\s*(C\d+)\s*\|\s*(verified|inferred|chosen|planned|unknown)\s*\|", evidence_body, re.MULTILINE | re.IGNORECASE)
        }
        payload, omissions, author_anchor, teaching_coverage = _parse_payload(body)
        format_match = re.search(r"^-\s*format:\s*(.*)$", body, re.MULTILINE | re.IGNORECASE)
        required_match = re.search(r"^-\s*required payload:\s*(.*)$", body, re.MULTILINE | re.IGNORECASE)
        required = tuple(_normalise_payload_type(item) for item in re.split(r"[,;]", required_match.group(1)) if item.strip()) if required_match and required_match.group(1).strip().lower() not in {"none", "n/a"} else ()
        beats.append(Beat(beat_id, title, status, narrative, evidence_states, payload, omissions, author_anchor, format_match.group(1).strip().lower() if format_match else "", required, (), teaching_coverage))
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


def _format_payload_requirements(beat: Beat) -> set[str]:
    requirements = set(beat.required_payload)
    format_text = beat.format.lower()
    for token, payload_type in (
        ("equation", "equations"),
        ("code", "code"),
        ("checklist", "checklist"),
        ("example", "examples"),
        ("source fragment", "source_fragments"),
    ):
        if token in format_text:
            requirements.add(payload_type)
    return requirements


_TEACHING_SECTIONS = {
    "derive": "derivation",
    "intuition": "intuition",
    "consequence": "consequence",
    "worked_example": "worked_example",
}


def _validate_teaching_obligations(shape: Shape, beat: Beat, planned: Beat) -> None:
    obligations = planned.teaching_obligations
    if shape.derivation_detail == "high" and "equations" in _format_payload_requirements(planned) and not obligations:
        raise DraftBlocked(
            "BLOCKED_MISSING_TEACHING_PLAN",
            f"Beat {beat.beat_id} carries equations in a high-derivation article but declares no teaching obligations.",
        )
    if not obligations:
        return
    for obligation in obligations:
        section = _TEACHING_SECTIONS[obligation]
        if not beat.payload.get(section, "").strip():
            raise DraftBlocked(
                "BLOCKED_MISSING_TEACHING_OBLIGATION",
                f"Beat {beat.beat_id} is missing teaching obligation '{obligation}' ({section} section).",
            )
        if beat.teaching_coverage.get(obligation) != "satisfied":
            raise DraftBlocked(
                "BLOCKED_MISSING_TEACHING_OBLIGATION",
                f"Beat {beat.beat_id} does not mark teaching obligation '{obligation}' as satisfied.",
            )


def _validate_beat_payload(shape: Shape, beat: Beat) -> None:
    planned = next(item for item in shape.beats if item.beat_id == beat.beat_id)
    required = _format_payload_requirements(planned)
    for payload_type in required:
        if payload_type not in beat.payload and payload_type not in beat.omissions:
            raise DraftBlocked(
                "BLOCKED_MISSING_PAYLOAD",
                f"Beat {beat.beat_id} requires payload '{payload_type}' or an explicit omission reason.",
            )
    if planned.author_anchor and beat.author_anchor != planned.author_anchor:
        raise DraftBlocked(
            "BLOCKED_MISSING_AUTHOR_ANCHOR",
            f"Beat {beat.beat_id} must carry author anchor {planned.author_anchor}.",
        )
    if planned.author_anchor:
        anchor_content = shape.author_anchors.get(planned.author_anchor, "")
        integrated = beat.narrative + "\n" + beat.payload.get("explanation", "")
        first_person_present = bool(re.search(r"(?<![A-Za-z])(I|我)(?![A-Za-z])", integrated))
        if not anchor_content or (anchor_content not in integrated and not first_person_present):
            raise DraftBlocked(
                "BLOCKED_UNINTEGRATED_AUTHOR_ANCHOR",
                f"Beat {beat.beat_id} must integrate author anchor {planned.author_anchor} into Narrative or Explanation.",
            )
    _validate_teaching_obligations(shape, beat, planned)
    if "self_test_items" in shape.preservation:
        entries = _payload_entries(beat, "self_test")
        for entry in entries:
            state = entry.get("status", "").lower()
            if not entry.get("question", "").strip():
                raise DraftBlocked("BLOCKED_UNANSWERED_SELF_TEST", f"Beat {beat.beat_id} contains a self-test without a question.")
            if state == "answered" and not (entry.get("quick_answer", "").strip() or entry.get("derivation", "").strip()):
                raise DraftBlocked("BLOCKED_UNANSWERED_SELF_TEST", f"Self-test {entry.get('id', '?')} has no answer.")
            if state == "unresolved" and not entry.get("unresolved_reason", "").strip():
                raise DraftBlocked("BLOCKED_UNANSWERED_SELF_TEST", f"Self-test {entry.get('id', '?')} must explain why it is unresolved.")
            if state not in {"answered", "unresolved"}:
                raise DraftBlocked("BLOCKED_UNANSWERED_SELF_TEST", f"Self-test {entry.get('id', '?')} must be answered or explicitly unresolved.")


def _payload_count(beat: Beat, payload_type: str) -> int:
    return len(_payload_entries(beat, payload_type))


def _rendered_payload_count(rendered: str, payload_type: str, beats: tuple[Beat, ...], shape: Shape) -> int:
    if payload_type in {"equations", "code", "examples", "checklist", "self_test_items", "self_test", "source_fragments"}:
        if payload_type == "source_fragments":
            return 0
        canonical = "self_test" if payload_type == "self_test_items" else payload_type
        count = 0
        for beat in beats:
            for entry in _payload_entries(beat, canonical):
                if canonical == "self_test":
                    answer = entry.get("quick_answer", "").strip() or entry.get("derivation", "").strip()
                    present = bool(entry.get("question", "").strip() and answer and entry["question"].strip() in rendered and answer in rendered)
                else:
                    content = _entry_content(entry)
                    present = bool(content and (_render_equation_content(content) if canonical == "equations" else content) in rendered)
                count += int(present)
        return count
    if payload_type == "author_anchors":
        return sum(
            1
            for beat in beats
            if beat.author_anchor
            and (
                shape.author_anchors.get(beat.author_anchor, "") in (beat.narrative + "\n" + beat.payload.get("explanation", ""))
                or bool(re.search(r"(?<![A-Za-z])(I|我)(?![A-Za-z])", beat.narrative + "\n" + beat.payload.get("explanation", "")))
            )
        )
    if payload_type == "citations":
        return len({claim_id for beat in beats for claim_id in beat.evidence_states})
    return sum(_payload_count(beat, payload_type) for beat in beats)


def _retention_report(shape: Shape, beats: tuple[Beat, ...], rendered: str) -> dict[str, dict[str, object]]:
    report: dict[str, dict[str, object]] = {}
    for payload_type, (planned, required) in shape.preservation.items():
        normalized = payload_type
        rendered_count = _rendered_payload_count(rendered, normalized, beats, shape)
        omitted = sum(1 for beat in beats if normalized in beat.omissions)
        sidecar_count = sum(
            1
            for item in _payload_provenance(beats, shape)
            if item["type"] == normalized
            or (normalized == "self_test_items" and item["type"] == "self_test")
            or (normalized == "author_anchors" and item["type"] == "author_anchor")
        )
        if normalized == "source_fragments":
            status = "preserved" if sidecar_count >= planned else "explicitly_omitted" if sidecar_count + omitted >= planned else "incomplete"
        elif normalized == "self_test_items":
            answered = sum(1 for beat in beats for entry in _payload_entries(beat, "self_test") if entry.get("status", "").lower() == "answered")
            unresolved = sum(1 for beat in beats for entry in _payload_entries(beat, "self_test") if entry.get("status", "").lower() == "unresolved")
            status = "preserved" if answered >= planned else "explicitly_unresolved" if answered + unresolved >= planned else "incomplete"
        else:
            answered = unresolved = 0
            status = "preserved" if rendered_count >= planned else "explicitly_omitted" if rendered_count + omitted >= planned else "incomplete"
        report[normalized] = {
            "planned": planned,
            "rendered": rendered_count,
            "sidecar": sidecar_count,
            "explicitly_omitted": omitted,
            "required": required,
            "status": status,
        }
        covered = sidecar_count if normalized == "source_fragments" else answered + unresolved if normalized == "self_test_items" else rendered_count
        if required and covered + omitted < planned:
            raise DraftBlocked(
                "BLOCKED_CONTENT_RETENTION",
                f"Preservation plan requires {planned} {normalized}, but only {covered} preserved and {omitted} explicitly omitted.",
            )
    return report


def _render_beat(beat: Beat, shape: Shape) -> str:
    chunks = [beat.narrative.strip()]
    for payload_type in ("explanation", "equations", "code", "examples", "checklist", "self_test", "derivation", "intuition", "consequence", "worked_example"):
        entries = _payload_entries(beat, payload_type)
        if entries:
            if payload_type == "code":
                chunks.append("\n\n".join(entry.get("raw", "").strip() for entry in entries))
            elif payload_type == "equations":
                chunks.append("\n\n".join(_render_equation_content(_entry_content(entry)) for entry in entries if _entry_content(entry)))
            elif payload_type == "self_test":
                for entry in entries:
                    question = entry.get("question", "").strip()
                    answer = entry.get("quick_answer", "").strip()
                    derivation = entry.get("derivation", "").strip()
                    if entry.get("status", "").lower() == "unresolved":
                        chunks.append(f"**Self-test (unresolved):** {question}\n\n**Reason:** {entry.get('unresolved_reason', '').strip()}")
                    else:
                        answer_text = answer or derivation
                        detail = f"\n\n{derivation}" if answer and derivation else ""
                        chunks.append(f"**Self-test:** {question}\n\n**Quick answer:** {answer_text}{detail}")
            else:
                chunks.append("\n\n".join(_entry_content(entry) for entry in entries if _entry_content(entry)))
    return "\n\n".join(chunk for chunk in chunks if chunk)


def preflight(shape_path: Path, beats_path: Path, source_root: Path, config_path: Path) -> tuple[Shape, tuple[Beat, ...], dict[str, str]]:
    shape = parse_shape(shape_path)
    if compute_manifest(source_root) != shape.snapshot:
        raise DraftBlocked("BLOCKED_STALE_SHAPE", "Source snapshot is stale; re-run writing-shape.")
    beats = parse_beats(beats_path)
    planned_ids = tuple(beat.beat_id for beat in shape.beats)
    actual_ids = tuple(beat.beat_id for beat in beats)
    if len(beats) != len(shape.beats):
        raise DraftBlocked("BLOCKED_MISSING_BEAT", "Every Shape section must have exactly one Beat.")
    if actual_ids != planned_ids:
        raise DraftBlocked("BLOCKED_BEAT_ORDER", "Beat order does not match Shape order.")
    if any(beat.title != planned.title for beat, planned in zip(beats, shape.beats)):
        raise DraftBlocked("BLOCKED_BEAT_ORDER", "Beat titles do not match Shape Beat titles.")
    if any(beat.status != "done" for beat in beats):
        raise DraftBlocked("BLOCKED_INCOMPLETE_BEAT", "Every Beat must be [x] done before Draft.")
    for beat in beats:
        _validate_beat_payload(shape, beat)
        for claim_id, state in beat.evidence_states.items():
            if claim_id not in shape.evidence_states:
                raise DraftBlocked("BLOCKED_NEW_CLAIM_ID", f"Beat references unknown claim ID: {claim_id}")
            if shape.evidence_states[claim_id] != state:
                raise DraftBlocked("BLOCKED_EVIDENCE_STATE_UPGRADE", f"Evidence state differs for {claim_id}.")
    return shape, beats, parse_config(config_path)


def _yaml_scalar(value: object) -> str:
    if isinstance(value, str):
        return '"' + value.replace('"', '\\"') + '"'
    if isinstance(value, list):
        return "[" + ", ".join(_yaml_scalar(item) for item in value) + "]"
    return str(value).lower() if isinstance(value, bool) else str(value)


def assemble_draft(shape_path: Path, beats_path: Path, source_root: Path, config_path: Path, output_path: Path, frontmatter: dict[str, object]) -> dict[str, object]:
    shape, beats, config = preflight(shape_path, beats_path, source_root, config_path)
    if not frontmatter.get("title") or not frontmatter.get(config["date_field"]) or not frontmatter.get(config["status_field"]):
        raise DraftBlocked("BLOCKED_FRONTMATTER", "Approved front matter values are incomplete.")
    lines = ["---"]
    for key, value in frontmatter.items():
        lines.append(f"{key}: {_yaml_scalar(value)}")
    lines.extend(["---", ""])
    by_id = {beat.beat_id: beat for beat in beats}
    for macro in shape.macro_sections:
        lines.extend([f"## {macro.title}", ""])
        lines.append("\n\n".join(_render_beat(by_id[beat_id], shape) for beat_id in macro.beat_ids))
        lines.append("")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    rendered = "\n".join(lines).rstrip() + "\n"
    retention = _retention_report(shape, beats, rendered)
    output_path.write_text(rendered, encoding="utf-8")
    return {
        "created_file": str(output_path),
        "filename_pattern": config["filename_pattern"],
        "frontmatter_schema": frontmatter.get("schema", "legacy"),
        "sections": len(shape.macro_sections),
        "beats": len(beats),
        "evidence_ids": sorted({claim_id for beat in beats for claim_id in beat.evidence_states}),
        "preflight": "PASS",
        "checks": ["approved_shape", "fresh_source_snapshot", "one_completed_beat_per_planned_beat", "shape_beat_order_match", "evidence_state_inheritance", "content_retention", "hugo_schema_resolved"],
        "content_retention": retention,
        "payload_provenance": _payload_provenance(beats, shape),
        "unresolved_items": [],
        "recommended_next_skill": "blog-editor",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate and assemble an approved Shape plus completed Beats into a Hugo draft.")
    parser.add_argument("shape", type=Path)
    parser.add_argument("beats", type=Path)
    parser.add_argument("source_root", type=Path)
    parser.add_argument("config", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--frontmatter-json", type=Path, required=True, help="Path to a JSON object containing approved front matter values.")
    args = parser.parse_args()
    try:
        frontmatter = json.loads(args.frontmatter_json.read_text(encoding="utf-8"))
        if not isinstance(frontmatter, dict):
            raise DraftBlocked("BLOCKED_FRONTMATTER", "Front matter JSON must contain an object.")
        report = assemble_draft(args.shape, args.beats, args.source_root, args.config, args.output, frontmatter)
    except (DraftBlocked, OSError, json.JSONDecodeError) as error:
        code = error.code if isinstance(error, DraftBlocked) else "BLOCKED_INPUT"
        detail = error.detail if isinstance(error, DraftBlocked) else str(error)
        print(f"DRAFT_BLOCKED {code}: {detail}")
        return 1
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    print(json.dumps({"event": "DRAFT_READY", **report}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

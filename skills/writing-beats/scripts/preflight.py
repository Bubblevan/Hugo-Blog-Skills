"""Deterministic pre-flight and strict-order helpers for Writing Beats.

The canonical Shape contract is macro-section -> one or more planned beats.
Legacy section-shaped artifacts remain readable as a compatibility fallback.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, replace
from pathlib import Path

from verify_snapshot import verify_snapshot


@dataclass(frozen=True)
class BeatPlan:
    beat_id: str
    title: str
    dependencies: tuple[str, ...]
    introduces: tuple[str, ...]
    evidence_ids: tuple[str, ...]
    format: str = ""
    required_payload: tuple[str, ...] = ()
    author_anchor: str = ""
    teaching_obligations: tuple[str, ...] = ()

    @property
    def number(self) -> int | str:
        return int(self.beat_id) if self.beat_id.isdigit() else self.beat_id


@dataclass(frozen=True)
class MacroSection:
    number: int
    title: str
    beats: tuple[BeatPlan, ...]
    author_anchor: str = ""


@dataclass(frozen=True)
class ShapeContract:
    status: str
    macro_sections: tuple[MacroSection, ...]
    grounded: frozenset[str]
    evidence_ids: frozenset[str]
    claim_refs: frozenset[str]
    derivation_detail: str = ""

    @property
    def sections(self) -> tuple[BeatPlan, ...]:
        """Flatten planned beats for compatibility with the old helper API."""
        return tuple(beat for macro in self.macro_sections for beat in macro.beats)


@dataclass(frozen=True)
class PreflightResult:
    code: str
    detail: str
    shape: ShapeContract | None = None


def _section(text: str, heading: str) -> str:
    match = re.search(
        rf"^## {re.escape(heading)}\s*$([\s\S]*?)(?=^## |\Z)",
        text,
        re.MULTILINE,
    )
    return match.group(1) if match else ""


def _values(value: str) -> tuple[str, ...]:
    value = value.strip()
    if not value or value.lower() in {"none", "n/a", "-"}:
        return ()
    return tuple(item.strip().strip("`").lower() for item in re.split(r"[,;]", value) if item.strip())


def _fields(body: str) -> dict[str, str]:
    values: dict[str, str] = {}
    for line in body.splitlines():
        match = re.match(
            r"^-\s*(depends_on|introduces|evidence references|format|required payload|author anchor|teaching obligations):\s*(.*)$",
            line.strip(),
            re.IGNORECASE,
        )
        if match:
            values[match.group(1).lower()] = match.group(2)
    return values


def _beat_plan(beat_id: str, title: str, body: str) -> BeatPlan:
    fields = _fields(body)
    return BeatPlan(
        beat_id=beat_id,
        title=title.strip(),
        dependencies=_values(fields.get("depends_on", "")),
        introduces=_values(fields.get("introduces", "")),
        evidence_ids=tuple(sorted(set(re.findall(r"\bC\d+\b", fields.get("evidence references", ""))))),
        format=fields.get("format", "").strip().lower(),
        required_payload=_values(fields.get("required payload", "")),
        author_anchor=(
            "" if fields.get("author anchor", "").split("|", 1)[0].strip().lower() in {"", "none", "n/a"}
            else fields.get("author anchor", "").split("|", 1)[0].strip()
        ),
        teaching_obligations=tuple(
            item.strip().lower().replace("-", "_").replace(" ", "_")
            for item in re.split(r"[,;]", fields.get("teaching obligations", ""))
            if item.strip().lower().replace("-", "_").replace(" ", "_") in {"derive", "intuition", "consequence", "worked_example"}
        ),
    )


def _parse_structure(structure: str) -> tuple[MacroSection, ...]:
    macro_headings = list(re.finditer(
        r"^###\s+Macro Section\s+(\d+)[.:]\s*(.+)$", structure, re.MULTILINE | re.IGNORECASE
    ))
    if macro_headings:
        macros: list[MacroSection] = []
        for index, heading in enumerate(macro_headings):
            end = macro_headings[index + 1].start() if index + 1 < len(macro_headings) else len(structure)
            body = structure[heading.end() : end]
            beat_headings = list(re.finditer(
                r"^####\s+Beat\s+([0-9]+(?:\.[0-9]+)?)[.:]\s*(.+)$", body, re.MULTILINE | re.IGNORECASE
            ))
            beats = tuple(
                _beat_plan(
                    beat.group(1),
                    beat.group(2),
                    body[beat.end() : beat_headings[pos + 1].start() if pos + 1 < len(beat_headings) else len(body)],
                )
                for pos, beat in enumerate(beat_headings)
            )
            anchor_match = re.search(r"^-\s*author anchor:\s*([^|\n]+)", body, re.MULTILINE | re.IGNORECASE)
            anchor = anchor_match.group(1).strip() if anchor_match else ""
            if anchor.lower() in {"none", "n/a"}:
                anchor = ""
            if anchor and beats and not beats[0].author_anchor:
                beats = (replace(beats[0], author_anchor=anchor),) + beats[1:]
            macros.append(MacroSection(int(heading.group(1)), heading.group(2).strip(), beats, anchor))
        return tuple(macros)

    # Compatibility with the v0.2-alpha section=beat shape.
    legacy_headings = list(re.finditer(r"^###\s+(\d+)[.:]\s*(.+)$", structure, re.MULTILINE))
    return tuple(
        MacroSection(
            int(heading.group(1)),
            heading.group(2).strip(),
            (_beat_plan(
                heading.group(1),
                heading.group(2),
                structure[heading.end() : legacy_headings[index + 1].start() if index + 1 < len(legacy_headings) else len(structure)],
            ),),
        )
        for index, heading in enumerate(legacy_headings)
    )


def parse_shape(shape_path: Path) -> ShapeContract:
    text = shape_path.read_text(encoding="utf-8")
    status_match = re.search(r"^-\s*state:\s*(\S+)", _section(text, "Status"), re.MULTILINE)
    status = status_match.group(1).lower() if status_match else "missing"
    macro_sections = _parse_structure(_section(text, "Approved structure"))
    grounding = _section(text, "Grounding ledger")
    grounded = {
        match.group(1).strip().lower()
        for match in re.finditer(r"^\|\s*([^|]+?)\s*\|\s*(grounded)\s*\|", grounding, re.IGNORECASE | re.MULTILINE)
        if match.group(1).strip().lower() != "concept"
    }
    evidence = _section(text, "Evidence ledger")
    evidence_ids = frozenset(re.findall(r"^\|\s*(C\d+)\s*\|", evidence, re.MULTILINE))
    claim_refs = frozenset(re.findall(r"\bC\d+\b", _section(text, "Approved structure")))
    intent = _section(text, "Article intent")
    detail_match = re.search(r"derivation_detail\s*:\s*(low|medium|high)", intent, re.IGNORECASE)
    detail = detail_match.group(1).lower() if detail_match else "high" if re.search(r"derivation\s+detail[^\n]*(?:high|detailed)", intent, re.IGNORECASE) or re.search(r"knowledge\s+policy\s*:\s*high\b", intent, re.IGNORECASE) else ""
    return ShapeContract(status, macro_sections, frozenset(grounded), evidence_ids, claim_refs, detail)


def _has_cycle(sections: tuple[BeatPlan, ...]) -> bool:
    graph = {concept: set(section.dependencies) for section in sections for concept in section.introduces}
    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(node: str) -> bool:
        if node in visiting:
            return True
        if node in visited or node not in graph:
            return False
        visiting.add(node)
        if any(visit(dependency) for dependency in graph[node]):
            return True
        visiting.remove(node)
        visited.add(node)
        return False

    return any(visit(node) for node in graph)


def _required_from_format(beat: BeatPlan) -> set[str]:
    required = set(beat.required_payload)
    for token, payload_type in (
        ("equation", "equations"),
        ("code", "code"),
        ("checklist", "checklist"),
        ("example", "examples"),
        ("source fragment", "source_fragments"),
    ):
        if token in beat.format:
            required.add(payload_type)
    return required


def preflight(shape_path: Path, source_root: Path) -> PreflightResult:
    shape = parse_shape(shape_path)
    if shape.status != "approved":
        return PreflightResult("BLOCKED_UNAPPROVED_SHAPE", "Shape status is not approved.", shape)
    matches, detail = verify_snapshot(shape_path, source_root)
    if not matches:
        return PreflightResult("BLOCKED_STALE_SHAPE", "Source changed since Shape. Re-run writing-shape.", shape)
    missing = sorted(shape.claim_refs - shape.evidence_ids)
    if missing:
        return PreflightResult("BLOCKED_MISSING_EVIDENCE", "Missing evidence ledger rows: " + ", ".join(missing), shape)
    if not shape.sections or any(len(section.introduces) != 1 for section in shape.sections):
        return PreflightResult("BLOCKED_INVALID_SHAPE", "Every planned Beat must introduce exactly one concept.", shape)
    undeclared = [
        f"{beat.beat_id}: {payload_type}"
        for beat in shape.sections
        for payload_type in _required_from_format(beat)
        if payload_type not in set(beat.required_payload)
    ]
    if undeclared:
        return PreflightResult(
            "BLOCKED_INVALID_SHAPE",
            "Shape format promises payload without declaring required payload: " + ", ".join(undeclared),
            shape,
        )
    if shape.derivation_detail == "high":
        missing_teaching_plan = [
            beat.beat_id for beat in shape.sections
            if "equations" in _required_from_format(beat) and not beat.teaching_obligations
        ]
        if missing_teaching_plan:
            return PreflightResult(
                "BLOCKED_MISSING_TEACHING_PLAN",
                "High-derivation equation Beats need teaching obligations: " + ", ".join(missing_teaching_plan),
                shape,
            )
    if any(not macro.beats for macro in shape.macro_sections):
        return PreflightResult("BLOCKED_INVALID_SHAPE", "Every Macro Section must contain at least one Beat.", shape)
    if _has_cycle(shape.sections):
        return PreflightResult("BLOCKED_CIRCULAR_DEPENDENCY", "Shape section dependencies contain a cycle.", shape)
    return PreflightResult("PREFLIGHT_OK", detail, shape)


def _completed_ids(completed: set[int] | set[str] | frozenset[int] | frozenset[str]) -> set[str]:
    return {str(number) for number in completed}


def reachable_sections(shape: ShapeContract, grounded: set[str] | frozenset[str], completed: set[int] | set[str] | frozenset[int] | frozenset[str]) -> tuple[BeatPlan, ...]:
    """Return dependency-satisfied Beats for diagnostics only, never selection."""
    completed_ids = _completed_ids(completed)
    return tuple(section for section in shape.sections if section.beat_id not in completed_ids and set(section.dependencies).issubset(grounded))


def next_section(shape: ShapeContract, completed: set[int] | set[str] | frozenset[int] | frozenset[str]) -> BeatPlan | None:
    """Return the first incomplete Beat in approved Macro Section/Beat order."""
    completed_ids = _completed_ids(completed)
    return next((section for section in shape.sections if section.beat_id not in completed_ids), None)


def validate_next_section(shape: ShapeContract, grounded: set[str] | frozenset[str], completed: set[int] | set[str] | frozenset[int] | frozenset[str]) -> tuple[bool, str]:
    section = next_section(shape, completed)
    if section is None:
        return False, "All beats completed"
    missing = sorted(set(section.dependencies) - set(grounded))
    if missing:
        return False, "BLOCKED_GROUNDING_GAP: " + ", ".join(missing)
    if len(section.introduces) != 1:
        return False, "a Beat must introduce exactly one concept"
    if section.introduces[0] in set(grounded):
        return False, "Beat concept is already grounded"
    return True, "next approved section is reachable"


def validate_one_beat(shape: ShapeContract, selected_number: int | str, grounded_before: set[str] | frozenset[str], completed: set[int] | set[str] | frozenset[int] | frozenset[str]) -> tuple[bool, str]:
    """Validate that the selected Beat is the next ordered, reachable Beat."""
    section = next_section(shape, completed)
    if section is None:
        return False, "All beats completed"
    if str(selected_number) != section.beat_id:
        return False, "selected beat is not the next approved section"
    valid, detail = validate_next_section(shape, grounded_before, completed)
    if not valid:
        return False, detail
    return True, "one reachable beat selected"

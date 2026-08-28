#!/usr/bin/env python3
"""Deterministic pre-flight and strict-order helpers for Writing Beats."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

from verify_snapshot import verify_snapshot


@dataclass(frozen=True)
class BeatSection:
    number: int
    title: str
    dependencies: tuple[str, ...]
    introduces: tuple[str, ...]
    evidence_ids: tuple[str, ...]


@dataclass(frozen=True)
class ShapeContract:
    status: str
    sections: tuple[BeatSection, ...]
    grounded: frozenset[str]
    evidence_ids: frozenset[str]
    claim_refs: frozenset[str]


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
    return tuple(
        item.strip().strip("`").lower()
        for item in re.split(r"[,;]", value)
        if item.strip()
    )


def parse_shape(shape_path: Path) -> ShapeContract:
    text = shape_path.read_text(encoding="utf-8")
    status_match = re.search(r"^-\s*state:\s*(\S+)", _section(text, "Status"), re.MULTILINE)
    status = status_match.group(1).lower() if status_match else "missing"

    structure = _section(text, "Approved structure")
    heading_pattern = re.compile(r"^###\s+(\d+)[.:]\s*(.+)$", re.MULTILINE)
    headings = list(heading_pattern.finditer(structure))
    sections: list[BeatSection] = []
    for index, heading in enumerate(headings):
        body_end = headings[index + 1].start() if index + 1 < len(headings) else len(structure)
        body = structure[heading.end() : body_end]
        fields: dict[str, str] = {}
        for line in body.splitlines():
            match = re.match(r"^-\s*(depends_on|introduces|evidence references):\s*(.*)$", line.strip())
            if match:
                fields[match.group(1)] = match.group(2)
        sections.append(
            BeatSection(
                number=int(heading.group(1)),
                title=heading.group(2).strip(),
                dependencies=_values(fields.get("depends_on", "")),
                introduces=_values(fields.get("introduces", "")),
                evidence_ids=tuple(sorted(set(re.findall(r"\bC\d+\b", fields.get("evidence references", ""))))),
            )
        )

    grounding = _section(text, "Grounding ledger")
    grounded: set[str] = set()
    row_pattern = re.compile(r"^\|\s*([^|]+?)\s*\|\s*(grounded)\s*\|", re.IGNORECASE | re.MULTILINE)
    for match in row_pattern.finditer(grounding):
        concept = match.group(1).strip().lower()
        if concept != "concept":
            grounded.add(concept)

    evidence = _section(text, "Evidence ledger")
    evidence_ids = frozenset(re.findall(r"^\|\s*(C\d+)\s*\|", evidence, re.MULTILINE))
    claim_refs = frozenset(re.findall(r"\bC\d+\b", structure))
    return ShapeContract(status, tuple(sections), frozenset(grounded), evidence_ids, claim_refs)


def _has_cycle(sections: tuple[BeatSection, ...]) -> bool:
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

    if any(len(section.introduces) != 1 for section in shape.sections):
        return PreflightResult("BLOCKED_INVALID_SHAPE", "Every approved section must introduce exactly one concept.", shape)

    if _has_cycle(shape.sections):
        return PreflightResult("BLOCKED_CIRCULAR_DEPENDENCY", "Shape section dependencies contain a cycle.", shape)

    return PreflightResult("PREFLIGHT_OK", detail, shape)


def reachable_sections(
    shape: ShapeContract,
    grounded: set[str] | frozenset[str],
    completed: set[int] | frozenset[int],
) -> tuple[BeatSection, ...]:
    """Return dependency-satisfied sections for diagnostics only, never selection."""
    return tuple(
        section
        for section in shape.sections
        if section.number not in completed and set(section.dependencies).issubset(grounded)
    )


def next_section(
    shape: ShapeContract,
    completed: set[int] | frozenset[int],
) -> BeatSection | None:
    """Return the first incomplete section in the approved Shape order."""
    return next((section for section in shape.sections if section.number not in completed), None)


def validate_next_section(
    shape: ShapeContract,
    grounded: set[str] | frozenset[str],
    completed: set[int] | frozenset[int],
) -> tuple[bool, str]:
    section = next_section(shape, completed)
    if section is None:
        return False, "All beats completed"
    missing = sorted(set(section.dependencies) - set(grounded))
    if missing:
        return False, "BLOCKED_GROUNDING_GAP: " + ", ".join(missing)
    if len(section.introduces) != 1:
        return False, "a beat must introduce exactly one concept"
    if section.introduces[0] in set(grounded):
        return False, "beat concept is already grounded"
    return True, "next approved section is reachable"


def validate_one_beat(
    shape: ShapeContract,
    selected_number: int,
    grounded_before: set[str] | frozenset[str],
    completed: set[int] | frozenset[int],
) -> tuple[bool, str]:
    """Validate that the selected section is the next ordered, reachable section."""
    section = next_section(shape, completed)
    if section is None:
        return False, "All beats completed"
    if selected_number != section.number:
        return False, "selected beat is not the next approved section"
    valid, detail = validate_next_section(shape, grounded_before, completed)
    if not valid:
        return False, detail
    return True, "one reachable beat selected"

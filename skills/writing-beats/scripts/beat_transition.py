#!/usr/bin/env python3
"""Deterministic beat artifact transitions and evidence-state inheritance."""

from __future__ import annotations

import re


def beat_blocks(text: str) -> list[tuple[int, str]]:
    headings = list(re.finditer(r"^## Beat\s+(\d+):.*$", text, re.MULTILINE))
    blocks: list[tuple[int, str]] = []
    for index, heading in enumerate(headings):
        end = headings[index + 1].start() if index + 1 < len(headings) else len(text)
        # Inter-beat blank lines are structural separators; compare the beat's
        # actual content bytes so a normal append does not mutate old beats.
        blocks.append((int(heading.group(1)), text[heading.start() : end].rstrip("\r\n")))
    return blocks


def _status(block: str) -> str | None:
    if re.search(r"^-\s*\[ \]\s*ready_for_review\s*$", block, re.MULTILINE):
        return "ready_for_review"
    if re.search(r"^-\s*\[x\]\s*done\s*$", block, re.MULTILINE | re.IGNORECASE):
        return "done"
    return None


def validate_append_transition(before: str, after: str) -> tuple[bool, str]:
    """Require exactly one appended beat and preserve all previous beat bytes."""
    old_blocks = beat_blocks(before)
    new_blocks = beat_blocks(after)
    if len(new_blocks) != len(old_blocks) + 1:
        return False, "beat count must increase by exactly one"
    if [number for number, _ in new_blocks[:-1]] != [number for number, _ in old_blocks]:
        return False, "previous beat numbering or bytes changed"
    if any(new_blocks[index][1] != old_blocks[index][1] for index in range(len(old_blocks))):
        return False, "previous accepted beats changed"
    new_number, new_block = new_blocks[-1]
    expected_number = old_blocks[-1][0] + 1 if old_blocks else 1
    if new_number != expected_number:
        return False, "new beat is not the next beat number"
    if _status(new_block) != "ready_for_review":
        return False, "new beat must be ready_for_review"
    return True, "one beat appended for review"


def validate_approval_transition(before: str, after: str, target_number: int) -> tuple[bool, str]:
    """Allow only one ready-for-review beat to become done."""
    old_blocks = beat_blocks(before)
    new_blocks = beat_blocks(after)
    if len(new_blocks) != len(old_blocks):
        return False, "approval transition cannot add or remove beats"
    changed = 0
    for (old_number, old_block), (new_number, new_block) in zip(old_blocks, new_blocks):
        if old_number != new_number:
            return False, "beat numbering changed"
        if old_number == target_number:
            if _status(old_block) != "ready_for_review" or _status(new_block) != "done":
                return False, "target beat must transition ready_for_review -> done"
            old_normalized = re.sub(r"^-\s*\[ \]\s*ready_for_review\s*$", "STATUS", old_block, flags=re.MULTILINE)
            new_normalized = re.sub(r"^-\s*\[x\]\s*done\s*$", "STATUS", new_block, flags=re.MULTILINE | re.IGNORECASE)
            if old_normalized != new_normalized:
                return False, "approval changed content beyond the target status"
            changed += 1
        elif old_block != new_block:
            return False, "a non-target beat changed during approval"
    if changed != 1:
        return False, "exactly one target beat must be approved"
    return True, "one beat approved"


def evidence_states(shape_text: str) -> dict[str, str]:
    section_match = re.search(r"^## Evidence ledger\s*$([\s\S]*?)(?=^## |\Z)", shape_text, re.MULTILINE)
    section = section_match.group(1) if section_match else ""
    return {
        claim_id: state.lower()
        for claim_id, state in re.findall(
            r"^\|\s*(C\d+)\s*\|\s*[^|]+\|\s*(verified|inferred|chosen|planned|unknown)\s*\|",
            section,
            re.MULTILINE | re.IGNORECASE,
        )
    }


def beat_evidence_states(beat_text: str) -> dict[str, str]:
    section_match = re.search(r"^### Evidence references\s*$([\s\S]*?)(?=^### |\Z)", beat_text, re.MULTILINE)
    section = section_match.group(1) if section_match else ""
    return {
        claim_id: state.lower()
        for claim_id, state in re.findall(
            r"^\|\s*(C\d+)\s*\|\s*(verified|inferred|chosen|planned|unknown)\s*\|",
            section,
            re.MULTILINE | re.IGNORECASE,
        )
    }


def validate_evidence_state_inheritance(shape_text: str, beat_text: str) -> tuple[bool, str]:
    source = evidence_states(shape_text)
    inherited = beat_evidence_states(beat_text)
    missing = sorted(set(inherited) - set(source))
    if missing:
        return False, "beat references unknown evidence IDs: " + ", ".join(missing)
    mismatched = sorted(claim_id for claim_id, state in inherited.items() if source[claim_id] != state)
    if mismatched:
        return False, "beat evidence state differs for: " + ", ".join(mismatched)
    return True, "evidence states inherited unchanged"

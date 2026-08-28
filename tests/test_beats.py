"""Behavioral tests for the Writing Beats pre-flight and transition invariants."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills" / "writing-beats" / "scripts"
FIXTURES = ROOT / "tests" / "fixtures" / "beats"
PRODUCER_FIXTURE = ROOT / "tests" / "fixtures" / "writing-shape" / "shape.md"
PRODUCER_SOURCE = ROOT / "tests" / "fixtures" / "writing-shape" / "raw-material.md"
sys.path.insert(0, str(SCRIPTS))

from beat_transition import (  # noqa: E402
    validate_append_transition,
    validate_approval_transition,
    validate_evidence_state_inheritance,
)
from preflight import (  # noqa: E402
    next_section,
    parse_shape,
    preflight,
    reachable_sections,
    validate_next_section,
    validate_one_beat,
)


def fixture(name: str) -> Path:
    return FIXTURES / name


def source(name: str) -> Path:
    return FIXTURES / "sources" / name / "source.md"


def test_macro_sections_contain_multiple_ordered_beats() -> None:
    shape = parse_shape(fixture("shape-macro.md"))
    assert len(shape.macro_sections) == 2
    assert [beat.beat_id for beat in shape.macro_sections[0].beats] == ["1.1", "1.2"]
    assert [beat.beat_id for beat in shape.sections] == ["1.1", "1.2", "2.1"]
    assert next_section(shape, set()).beat_id == "1.1"
    assert next_section(shape, {"1.1"}).beat_id == "1.2"
    valid, detail = validate_one_beat(shape, "1.2", {"residual stream"}, {"1.1"})
    assert valid is True
    assert detail == "one reachable beat selected"


def test_macro_author_anchor_is_carried_to_first_beat() -> None:
    text = fixture("shape-macro.md").read_text(encoding="utf-8").replace(
        "- author anchor: none", "- author anchor: A01", 1
    )
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as directory:
        path = Path(directory) / "shape.md"
        path.write_text(text, encoding="utf-8")
        shape = parse_shape(path)
    assert shape.macro_sections[0].author_anchor == "A01"
    assert shape.sections[0].author_anchor == "A01"


def test_preflight_valid_shape_passes() -> None:
    result = preflight(fixture("shape-valid.md"), source("valid"))
    assert result.code == "PREFLIGHT_OK"


def test_real_writing_shape_output_is_consumable_by_beats() -> None:
    result = preflight(PRODUCER_FIXTURE, PRODUCER_SOURCE)
    assert result.code == "PREFLIGHT_OK"
    assert result.shape is not None
    assert result.shape.sections[0].introduces == ("selector contract",)
    assert result.shape.sections[1].dependencies == ("selector contract",)


def test_preflight_stale_snapshot_blocks() -> None:
    result = preflight(fixture("shape-stale-snapshot.md"), source("stale"))
    assert result.code == "BLOCKED_STALE_SHAPE"
    assert result.detail == "Source changed since Shape. Re-run writing-shape."


def test_preflight_missing_evidence_blocks() -> None:
    result = preflight(fixture("shape-missing-evidence.md"), source("missing"))
    assert result.code == "BLOCKED_MISSING_EVIDENCE"
    assert "C99" in result.detail


def test_preflight_circular_dependency_blocks() -> None:
    result = preflight(fixture("shape-circular-dependency.md"), source("circular"))
    assert result.code == "BLOCKED_CIRCULAR_DEPENDENCY"


def test_strict_order_uses_first_incomplete_section() -> None:
    shape = parse_shape(fixture("shape-valid.md"))
    diagnostics = reachable_sections(shape, shape.grounded, set())
    assert [section.number for section in diagnostics] == [1, 2]
    assert next_section(shape, set()).number == 1

    valid, detail = validate_one_beat(shape, 2, shape.grounded, set())
    assert valid is False
    assert detail == "selected beat is not the next approved section"


def test_beat_writes_one_at_a_time() -> None:
    shape = parse_shape(fixture("shape-valid.md"))
    before = """# Beats: selector-boundaries

## Beat 1: Input boundary

### Status
- [x] done
"""
    one_candidate = before + """
## Beat 2: Selection contract

### Status
- [ ] ready_for_review
"""
    two_candidates = one_candidate + """
## Beat 3: Retry boundary

### Status
- [ ] ready_for_review
"""
    valid, detail = validate_append_transition(before, one_candidate)
    assert valid is True
    assert detail == "one beat appended for review"
    invalid, detail = validate_append_transition(before, two_candidates)
    assert invalid is False
    assert detail == "beat count must increase by exactly one"

    changed_prior = one_candidate.replace("Input boundary", "Changed boundary", 1)
    invalid, detail = validate_append_transition(before, changed_prior)
    assert invalid is False
    assert detail == "previous accepted beats changed"

    completed = {1}
    grounded_after_first = set(shape.grounded) | {"request boundary"}
    assert next_section(shape, completed).number == 2
    assert validate_one_beat(shape, 2, grounded_after_first, completed)[0] is True


def test_approval_changes_only_one_review_status() -> None:
    before = """# Beats: selector-boundaries

## Beat 1: Input boundary

### Narrative
The selector receives a request.

### Status
- [ ] ready_for_review
"""
    approved = before.replace("[ ] ready_for_review", "[x] done")
    valid, detail = validate_approval_transition(before, approved, 1)
    assert valid is True
    assert detail == "one beat approved"

    tampered = approved.replace("The selector receives", "The rewritten selector receives")
    invalid, detail = validate_approval_transition(before, tampered, 1)
    assert invalid is False
    assert detail == "approval changed content beyond the target status"


def test_beat_respects_reachability() -> None:
    shape = parse_shape(fixture("shape-valid.md"))
    valid, detail = validate_next_section(shape, {"python test execution"}, {1, 2})
    assert valid is False
    assert detail == "BLOCKED_GROUNDING_GAP: selector contract"


def test_evidence_state_is_inherited_without_upgrade() -> None:
    shape_text = PRODUCER_FIXTURE.read_text(encoding="utf-8")
    beat = """## Beat 3: The next experiment

### Evidence references

| id | inherited state |
|---|---|
| C04 | planned |
"""
    valid, detail = validate_evidence_state_inheritance(shape_text, beat)
    assert valid is True
    assert detail == "evidence states inherited unchanged"

    upgraded = beat.replace("| C04 | planned |", "| C04 | verified |")
    invalid, detail = validate_evidence_state_inheritance(shape_text, upgraded)
    assert invalid is False
    assert detail == "beat evidence state differs for: C04"


@pytest.mark.parametrize("shape_name", [
    "shape-valid.md",
    "shape-stale-snapshot.md",
    "shape-missing-evidence.md",
    "shape-circular-dependency.md",
])
def test_fixture_is_not_blog_draft(shape_name: str) -> None:
    assert "blog-draft" not in fixture(shape_name).read_text(encoding="utf-8")

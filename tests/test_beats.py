"""Behavioral tests for the Writing Beats pre-flight and reachability invariants."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills" / "writing-beats" / "scripts"
FIXTURES = ROOT / "tests" / "fixtures" / "beats"
sys.path.insert(0, str(SCRIPTS))

from preflight import (  # noqa: E402
    parse_shape,
    preflight,
    reachable_sections,
    validate_one_beat,
)


def fixture(name: str) -> Path:
    return FIXTURES / name


def source(name: str) -> Path:
    return FIXTURES / "sources" / name / "source.md"


def test_preflight_valid_shape_passes() -> None:
    result = preflight(fixture("shape-valid.md"), source("valid"))
    assert result.code == "PREFLIGHT_OK"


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


def test_beat_writes_one_at_a_time() -> None:
    shape = parse_shape(fixture("shape-valid.md"))
    candidates = reachable_sections(shape, shape.grounded, set())
    assert [section.number for section in candidates] == [1]
    valid, detail = validate_one_beat(shape, 1, shape.grounded, set())
    assert valid is True
    assert detail == "one reachable beat selected"

    completed = {1}
    grounded_after_first = set(shape.grounded) | {"request boundary"}
    candidates_after_first = reachable_sections(shape, grounded_after_first, completed)
    assert [section.number for section in candidates_after_first] == [2]


def test_beat_respects_reachability() -> None:
    shape = parse_shape(fixture("shape-valid.md"))
    valid, detail = validate_one_beat(shape, 2, shape.grounded, set())
    assert valid is False
    assert detail == "selected beat is not reachable"


@pytest.mark.parametrize("shape_name", [
    "shape-valid.md",
    "shape-stale-snapshot.md",
    "shape-missing-evidence.md",
    "shape-circular-dependency.md",
])
def test_fixture_is_not_blog_draft(shape_name: str) -> None:
    assert "blog-draft" not in fixture(shape_name).read_text(encoding="utf-8")

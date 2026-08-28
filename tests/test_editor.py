"""Behavioral checks for the v0.2 Editor quality surfaces."""

from __future__ import annotations

import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EDITOR_SCRIPTS = ROOT / "skills" / "blog-editor" / "scripts"
sys.path.insert(0, str(EDITOR_SCRIPTS))

from prose_metrics import measure  # noqa: E402


BAD = ROOT / "tests" / "real-corpus" / "editor" / "cs336-lecture3-bad"
GOLDEN = ROOT / "tests" / "real-corpus" / "golden" / "cs336-lecture3-opening.md"


def test_bad_cs336_fixture_exposes_the_expected_review_surface() -> None:
    metrics = measure(BAD / "draft.md")
    expected = json.loads((BAD / "expected_findings.json").read_text(encoding="utf-8"))["expected_findings"]
    assert set(expected) == {
        "machine_gun_paragraphs",
        "excessive_heading_fragmentation",
        "rhetorical_filler",
        "weak_author_presence",
        "equation_explanation_gap",
        "unsupported_stability_claim",
    }
    assert metrics["single_sentence_paragraph_ratio"] == 1.0
    assert metrics["consecutive_short_paragraph_runs"] >= 4
    assert metrics["heading_density_per_1000_chars"] >= 20


def test_golden_cs336_target_has_developed_rhythm() -> None:
    metrics = measure(GOLDEN)
    assert metrics["single_sentence_paragraph_ratio"] < 0.5
    assert metrics["median_paragraph_chars"] >= 100
    assert metrics["consecutive_short_paragraph_runs"] <= 1
    assert metrics["heading_density_per_1000_chars"] < 10


def test_golden_target_preserves_author_anchor_and_derivation() -> None:
    text = GOLDEN.read_text(encoding="utf-8")
    assert "我第一次把 Transformer block 拆开时" in text
    assert "I + J_F J_Norm" in text
    assert "不能单独推出" in text

"""Behavioral tests for the source-grounded Hugo draft assembler."""

from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

import pytest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT_DIR = ROOT / "skills" / "blog-draft" / "scripts"
sys.path.insert(0, str(SCRIPT_DIR))

from assemble_draft import (  # noqa: E402
    DraftBlocked,
    assemble_draft,
    parse_shape,
    preflight,
    _render_equation_content,
)


CORPUS = ROOT / "tests" / "real-corpus"


def run_fixture(name: str) -> tuple[Path, Path, Path, Path, dict[str, object]]:
    root = CORPUS / name
    return (
        root / "shape.md",
        root / "beats.md",
        root / "source",
        root / "blog-config.md",
        json.loads((root / "frontmatter.json").read_text(encoding="utf-8")),
    )


def test_cs336_real_corpus_assembles_without_promoting_summary_claim() -> None:
    shape, beats, source, config, frontmatter = run_fixture("cs336-lecture")
    with TemporaryDirectory() as directory:
        output = Path(directory) / "draft.md"
        report = assemble_draft(shape, beats, source, config, output, frontmatter)
        rendered = output.read_text(encoding="utf-8")
        assert report["evidence_ids"] == ["C01", "C02", "C03"]
        assert "$$\nkv_index = query_head // group_size\n$$" in rendered
        assert "`kv_index = query_head // group_size`" not in rendered
        assert "\\[" not in rendered and "\\]" not in rendered
        assert "Can I explain why fewer key/value heads" in rendered
        assert "I want to explain the K/V sharing mechanism" in rendered
        assert not re.search(r"(?m)^\s*(source|locator|content):\s*", rendered)
        assert any(item["type"] == "equations" and item["source"] == "C01" for item in report["payload_provenance"])
        assert report["content_retention"]["equations"]["status"] == "preserved"
        assert report["content_retention"]["code"]["rendered"] == 1
        assert report["content_retention"]["self_test_items"]["rendered"] == 1
        assert "RMSNorm 保证训练稳定" in output.read_text(encoding="utf-8")


def test_project_recap_real_corpus_preserves_test_result_and_plan_state() -> None:
    shape, beats, source, config, frontmatter = run_fixture("project-recap")
    with TemporaryDirectory() as directory:
        output = Path(directory) / "draft.md"
        report = assemble_draft(shape, beats, source, config, output, frontmatter)
        expected = (shape.parent / "expected-draft.md").read_text(encoding="utf-8")
        rendered = output.read_text(encoding="utf-8")
        assert rendered == expected
        assert report["sections"] == 1
        assert report["beats"] == 2
        assert "89 passed in 12.41s" in rendered
        assert "后续 TODO" in rendered
        assert "完整的 Agent Memory architecture" not in rendered


def test_source_set_records_provenance_policy() -> None:
    cs336 = (CORPUS / "cs336-lecture" / "source-set.md").read_text(encoding="utf-8")
    recap = (CORPUS / "project-recap" / "source-set.md").read_text(encoding="utf-8")
    assert "chatgpt-summary.md | llm-summary" in cs336
    assert "official-notes.md | official-doc" in cs336
    assert "pytest-output.txt | test-log" in recap
    assert "todo.md | author-note" in recap
    assert "Raw material is not necessarily evidence." in cs336
    assert "Raw material is not necessarily evidence." in recap


def test_stale_source_blocks_draft() -> None:
    shape, beats, source, config, _ = run_fixture("cs336-lecture")
    with TemporaryDirectory() as directory:
        copied_source = Path(directory) / "source"
        shutil.copytree(source, copied_source)
        (copied_source / "official-notes.md").write_text(
            (copied_source / "official-notes.md").read_text(encoding="utf-8") + "\nChanged.\n",
            encoding="utf-8",
        )
        with pytest.raises(DraftBlocked, match="Source snapshot is stale") as error:
            preflight(shape, beats, copied_source, config)
        assert error.value.code == "BLOCKED_STALE_SHAPE"


def test_missing_shape_evidence_blocks_draft() -> None:
    shape, beats, source, config, _ = run_fixture("cs336-lecture")
    with TemporaryDirectory() as directory:
        copied_shape = Path(directory) / "shape.md"
        text = shape.read_text(encoding="utf-8").replace(
            "| C01 | GQA 使用少于 query heads 的 K/V heads，多个 query heads 可以共享一个 K/V head | verified |",
            "| C99 | GQA 使用少于 query heads 的 K/V heads，多个 query heads 可以共享一个 K/V head | verified |",
        )
        copied_shape.write_text(text, encoding="utf-8")
        with pytest.raises(DraftBlocked) as error:
            preflight(copied_shape, beats, source, config)
        assert error.value.code == "BLOCKED_MISSING_EVIDENCE"
        assert "C01" in error.value.detail


def test_incomplete_or_reordered_beats_block_draft() -> None:
    shape, beats, source, config, _ = run_fixture("project-recap")
    with TemporaryDirectory() as directory:
        copied_beats = Path(directory) / "beats.md"
        text = beats.read_text(encoding="utf-8").replace("- [x] done", "- [ ] ready_for_review", 1)
        copied_beats.write_text(text, encoding="utf-8")
        with pytest.raises(DraftBlocked) as error:
            preflight(shape, copied_beats, source, config)
        assert error.value.code == "BLOCKED_INCOMPLETE_BEAT"


def test_changed_or_new_beat_claim_id_blocks_draft() -> None:
    shape, beats, source, config, _ = run_fixture("project-recap")
    with TemporaryDirectory() as directory:
        copied_beats = Path(directory) / "beats.md"
        text = beats.read_text(encoding="utf-8").replace("| C03 | chosen |", "| C99 | chosen |")
        copied_beats.write_text(text, encoding="utf-8")
        with pytest.raises(DraftBlocked) as error:
            preflight(shape, copied_beats, source, config)
        assert error.value.code == "BLOCKED_NEW_CLAIM_ID"


def test_shape_parser_rejects_claim_referenced_without_ledger_row() -> None:
    shape, *_ = run_fixture("cs336-lecture")
    with TemporaryDirectory() as directory:
        copied_shape = Path(directory) / "shape.md"
        copied_shape.write_text(
            shape.read_text(encoding="utf-8").replace("evidence references: C01", "evidence references: C77"),
            encoding="utf-8",
        )
        with pytest.raises(DraftBlocked) as error:
            parse_shape(copied_shape)
        assert error.value.code == "BLOCKED_MISSING_EVIDENCE"
        assert "C77" in error.value.detail


def test_accumulation_note_blocks_when_rich_payload_is_stripped() -> None:
    shape, beats, source, config, frontmatter = run_fixture("cs336-lecture")
    with TemporaryDirectory() as directory:
        copied_beats = Path(directory) / "beats.md"
        stripped = beats.read_text(encoding="utf-8")
        for heading in ("Equations", "Code", "Checklist", "Author anchor"):
            stripped = re.sub(
                rf"^### {heading}\s*$[\s\S]*?(?=^### |\Z)",
                "",
                stripped,
                flags=re.MULTILINE,
            )
        copied_beats.write_text(stripped, encoding="utf-8")
        output = Path(directory) / "draft.md"
        with pytest.raises(DraftBlocked) as error:
            assemble_draft(shape, copied_beats, source, config, output, frontmatter)
        assert error.value.code == "BLOCKED_MISSING_PAYLOAD"


def test_supporting_source_fragments_stay_in_report_sidecar() -> None:
    shape, beats, source, config, frontmatter = run_fixture("cs336-lecture")
    with TemporaryDirectory() as directory:
        copied_shape = Path(directory) / "shape.md"
        copied_beats = Path(directory) / "beats.md"
        copied_shape.write_text(
            shape.read_text(encoding="utf-8").replace("| citations | 3 | yes |", "| source fragments | 1 | yes | C01 |\n| citations | 3 | yes |"),
            encoding="utf-8",
        )
        copied_beats.write_text(
            beats.read_text(encoding="utf-8").replace(
                "### Evidence references\n\n| id | inherited state |",
                "### Source fragments\n\n- source: official-notes.md\n  locator: paragraph 1\n  content: supporting fragment kept out of article prose\n\n### Evidence references\n\n| id | inherited state |",
                1,
            ),
            encoding="utf-8",
        )
        output = Path(directory) / "draft.md"
        report = assemble_draft(copied_shape, copied_beats, source, config, output, frontmatter)
        rendered = output.read_text(encoding="utf-8")
        assert "supporting fragment kept out of article prose" not in rendered
        assert any(item["type"] == "source_fragments" and item["content"] == "supporting fragment kept out of article prose" for item in report["payload_provenance"])
        assert report["content_retention"]["source_fragments"]["status"] == "preserved"


def test_swiglu_teaching_obligations_are_enforced() -> None:
    root = ROOT / "tests" / "fixtures" / "teaching"
    frontmatter = json.loads((root / "frontmatter.json").read_text(encoding="utf-8"))
    output = root / "_test-output.md"
    try:
        report = assemble_draft(root / "shape.md", root / "beats-good.md", root / "source.md", root / "blog-config.md", output, frontmatter)
        rendered = output.read_text(encoding="utf-8")
        assert report["preflight"] == "PASS"
        assert all(formula in rendered for formula in ("8d^2", "3dm", "m = 8d/3"))
        with pytest.raises(DraftBlocked, match="teaching obligation") as error:
            assemble_draft(root / "shape.md", root / "beats-bad.md", root / "source.md", root / "blog-config.md", output, frontmatter)
        assert error.value.code == "BLOCKED_MISSING_TEACHING_OBLIGATION"
    finally:
        output.unlink(missing_ok=True)


def test_checklist_does_not_count_as_answered_self_test() -> None:
    shape, beats, source, config, frontmatter = run_fixture("cs336-lecture")
    with TemporaryDirectory() as directory:
        copied_beats = Path(directory) / "beats.md"
        stripped = re.sub(
            r"^### Self-test\s*$[\s\S]*?(?=^### |\Z)",
            "",
            beats.read_text(encoding="utf-8"),
            flags=re.MULTILINE,
        )
        copied_beats.write_text(stripped, encoding="utf-8")
        with pytest.raises(DraftBlocked) as error:
            assemble_draft(shape, copied_beats, source, config, Path(directory) / "draft.md", frontmatter)
        assert error.value.code == "BLOCKED_CONTENT_RETENTION"


def test_equation_renderer_normalizes_latex_delimiters_for_hugo() -> None:
    assert _render_equation_content(r"\[x = y\]") == "$$\nx = y\n$$"
    assert _render_equation_content(r"\(x + y\)") == "$x + y$"

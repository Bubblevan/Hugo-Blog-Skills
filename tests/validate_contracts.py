"""Validate the first alpha contracts without touching a target Hugo site."""

from __future__ import annotations

import hashlib
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SHAPE = ROOT / "skills" / "writing-shape"
FIXTURE = ROOT / "tests" / "fixtures" / "writing-shape"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def check_skill_metadata() -> None:
    path = SHAPE / "SKILL.md"
    text = read(path)
    assert text.startswith("---\n"), "SKILL.md must start with YAML front matter"
    frontmatter, separator, body = text[4:].partition("\n---\n")
    assert separator, "SKILL.md front matter is not closed"
    assert re.search(r"^name:\s+writing-shape\s*$", frontmatter, re.MULTILINE)
    description = re.search(r"^description:\s*(.+)$", frontmatter, re.MULTILINE)
    assert description and len(description.group(1).strip()) > 40
    assert len(text.splitlines()) < 500, "SKILL.md exceeds the context budget"
    assert "[shape-artifact.md](references/shape-artifact.md)" in body


def check_required_contracts() -> None:
    for relative in (
        "contracts/claim-state.md",
        "contracts/grounding-ledger.md",
        "contracts/source-snapshot.md",
        "contracts/evidence-ledger.md",
        "contracts/article-intent.md",
        "contracts/author-anchor.md",
        "contracts/rich-payload.md",
        "contracts/teaching-obligations.md",
        "skills/writing-shape/references/shape-artifact.md",
    ):
        assert (ROOT / relative).is_file(), f"missing contract: {relative}"


def check_vendored_contracts() -> None:
    source_contracts = sorted((ROOT / "contracts").glob("*.md"))
    for skill_dir in sorted((ROOT / "skills").iterdir()):
        if not skill_dir.is_dir():
            continue
        refs = skill_dir / "references"
        for source in source_contracts:
            vendored = refs / source.name
            assert vendored.is_file(), f"{skill_dir.name} missing {source.name}"
            assert vendored.read_bytes() == source.read_bytes(), (
                f"vendored contract is stale: {vendored}"
            )


def check_shape_fixture() -> None:
    shape = read(FIXTURE / "shape.md")
    required = (
        "## Working title",
        "## Thesis",
        "## Audience prerequisites",
        "## Candidate openings",
        "## Source snapshot",
        "## Approved structure",
        "## Evidence ledger",
        "## Grounding ledger",
        "## New concepts to ground later",
        "## Missing material",
        "## Out of scope",
        "## Format decisions",
    )
    for heading in required:
        assert heading in shape, f"shape fixture lacks {heading}"
    assert shape.count("- depends_on:") == 3
    assert shape.count("- introduces:") == 3
    assert len(re.findall(r"- evidence references: C\d+", shape)) == 3
    for state in ("verified", "inferred", "chosen", "planned", "unknown"):
        assert state in shape, f"shape fixture does not exercise claim state {state}"
    digest_rows = re.findall(r"\| raw-material\.md \| ([0-9a-f]{64}) \|", shape)
    assert len(digest_rows) == 1, "shape fixture must contain one full source digest"
    assert digest_rows[0] == hashlib.sha256(
        (FIXTURE / "raw-material.md").read_bytes()
    ).hexdigest()
    assert len(re.findall(r"\| C\d+ \|", shape)) >= 5


def check_source_immutability_fixture() -> None:
    source = FIXTURE / "raw-material.md"
    expected_hash = "9bbe6efdfe3e04fc396eb799d5a5ffd9987fa91aa94d56a6e55e0817a1ab66e1"
    actual_hash = hashlib.sha256(source.read_bytes()).hexdigest()
    assert actual_hash == expected_hash, (
        "raw-material fixture changed; update the fixture deliberately and review "
        "the source-immutability test"
    )


def check_article_intent_contracts() -> None:
    intent = read(ROOT / "contracts" / "article-intent.md")
    anchors = read(ROOT / "contracts" / "author-anchor.md")
    for mode in ("accumulation-note", "project-recap", "distilled-essay"):
        assert f"`{mode}`" in intent, f"article intent missing {mode}"
    for kind in ("question", "misconception", "surprise", "decision", "failure", "experiment", "preference", "connection", "open_problem"):
        assert f"`{kind}`" in anchors, f"author anchor missing {kind}"
    assert "invent_personal_experience: false" in intent
    assert "invent a first-person story" in anchors


def main() -> None:
    check_skill_metadata()
    check_required_contracts()
    check_vendored_contracts()
    check_shape_fixture()
    check_source_immutability_fixture()
    check_article_intent_contracts()
    print("alpha contract checks passed")


if __name__ == "__main__":
    main()

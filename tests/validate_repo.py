"""Repository-wide Skill checks with an optional skills-ref integration."""

from __future__ import annotations

import re
import shutil
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
REQUIRED_NEW_SKILLS = {
    "writing-beats": (
        "scripts/verify_snapshot.py",
        "scripts/beat_transition.py",
        "references/beat-artifact.md",
        "references/rich-payload.md",
        "references/teaching-obligations.md",
    ),
    "blog-draft": (
        "scripts/assemble_draft.py",
        "references/draft-artifact.md",
        "references/teaching-obligations.md",
    ),
    "blog-editor": (
        "scripts/prose_metrics.py",
        "references/editorial-checklist.md",
    ),
}


def validate_skill(skill_dir: Path, skills_ref: str | None) -> None:
    skill_file = skill_dir / "SKILL.md"
    refs = skill_dir / "references"
    openai_yaml = skill_dir / "agents" / "openai.yaml"
    assert skill_file.is_file(), f"{skill_dir.name} missing SKILL.md"
    assert refs.is_dir(), f"{skill_dir.name} missing references/"
    assert openai_yaml.is_file(), f"{skill_dir.name} missing agents/openai.yaml"

    text = skill_file.read_text(encoding="utf-8")
    assert re.search(r"^name:\s+([a-z0-9-]+)\s*$", text, re.MULTILINE)
    match = re.search(r"^name:\s+([a-z0-9-]+)\s*$", text, re.MULTILINE)
    assert match.group(1) == skill_dir.name, f"name mismatch in {skill_file}"
    assert re.search(r"^description:\s*\S", text, re.MULTILINE)

    for markdown in skill_dir.rglob("*.md"):
        content = markdown.read_text(encoding="utf-8")
        assert not re.search(r"(?:[A-Za-z]:\\|/home/|/Users/|/root/)", content), (
            f"{markdown} contains an absolute local path"
        )

    if skills_ref:
        result = subprocess.run(
            [skills_ref, "validate", str(skill_dir)],
            capture_output=True,
            text=True,
            check=False,
        )
        assert result.returncode == 0, (
            f"{skill_dir} failed skills-ref validate:\n{result.stdout}\n{result.stderr}"
        )


def main() -> None:
    skills_ref = shutil.which("skills-ref")
    skill_dirs = sorted(path for path in SKILLS.iterdir() if path.is_dir())
    assert skill_dirs, "no Skill directories found"
    present_names = {path.name for path in skill_dirs}
    for skill_name, required_files in REQUIRED_NEW_SKILLS.items():
        assert skill_name in present_names, f"missing required Skill: {skill_name}"
        for relative in required_files:
            assert (SKILLS / skill_name / relative).is_file(), (
                f"{skill_name} missing required file: {relative}"
            )
    for skill_dir in skill_dirs:
        validate_skill(skill_dir, skills_ref)
    if skills_ref:
        print(f"repository Skill checks passed ({len(skill_dirs)} Skills; skills-ref used)")
    else:
        print(
            f"repository Skill checks passed ({len(skill_dirs)} Skills; "
            "skills-ref unavailable, local checks used)"
        )


if __name__ == "__main__":
    main()

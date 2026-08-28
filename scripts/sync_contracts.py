#!/usr/bin/env python3
"""Copy public contracts into every Skill for standalone distribution."""

from __future__ import annotations

import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CONTRACTS = ROOT / "contracts"
SKILLS = ROOT / "skills"


def main() -> None:
    contracts = sorted(CONTRACTS.glob("*.md"))
    if not contracts:
        raise SystemExit("no contracts found")

    for skill_dir in sorted(SKILLS.iterdir()):
        if not skill_dir.is_dir():
            continue
        ref_dir = skill_dir / "references"
        ref_dir.mkdir(exist_ok=True)
        for contract in contracts:
            shutil.copy2(contract, ref_dir / contract.name)
            print(f"synced {contract.name} -> {skill_dir.name}/references/")


if __name__ == "__main__":
    main()

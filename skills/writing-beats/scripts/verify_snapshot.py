#!/usr/bin/env python3
"""Compute and compare a SHA-256 source manifest recorded in a Shape artifact."""

from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path


class SnapshotError(ValueError):
    """The Shape artifact or source root cannot satisfy the snapshot contract."""


def compute_manifest(path: Path) -> dict[str, str]:
    """Recursively compute SHA-256 for all files under *path*."""
    if not path.exists():
        raise SnapshotError(f"source path does not exist: {path}")
    if path.is_file():
        return {path.name: hashlib.sha256(path.read_bytes()).hexdigest()}
    manifest: dict[str, str] = {}
    for file_path in sorted(path.rglob("*")):
        if file_path.is_file():
            relative = file_path.relative_to(path).as_posix()
            manifest[relative] = hashlib.sha256(file_path.read_bytes()).hexdigest()
    return manifest


def extract_manifest(shape_text: str) -> dict[str, str]:
    """Extract the complete SHA-256 table from ``## Source snapshot``."""
    lines = shape_text.splitlines()
    try:
        start = lines.index("## Source snapshot") + 1
    except ValueError as exc:
        raise SnapshotError("shape has no Source snapshot section") from exc

    end = len(lines)
    for index in range(start, len(lines)):
        if lines[index].startswith("## "):
            end = index
            break
    section = lines[start:end]
    algorithm = next(
        (line.split(":", 1)[1].strip().lower() for line in section if line.startswith("algorithm:")),
        None,
    )
    if algorithm != "sha256":
        raise SnapshotError("source snapshot algorithm must be sha256")

    row_pattern = re.compile(r"^\|\s*([^|]+?)\s*\|\s*([0-9a-fA-F]{64})\s*\|\s*$")
    manifest: dict[str, str] = {}
    for line in section:
        match = row_pattern.match(line.strip())
        if not match or match.group(1).strip().lower() == "path":
            continue
        relative_path, digest = match.groups()
        relative_path = relative_path.strip()
        if relative_path in manifest:
            raise SnapshotError(f"duplicate source path in manifest: {relative_path}")
        manifest[relative_path] = digest.lower()
    if not manifest:
        raise SnapshotError("source snapshot manifest is empty")
    return manifest


def verify_snapshot(shape_path: Path, source_root: Path) -> tuple[bool, str]:
    """Return whether the recorded and computed manifests are identical."""
    try:
        recorded = extract_manifest(shape_path.read_text(encoding="utf-8"))
        actual = compute_manifest(source_root)
    except (OSError, SnapshotError) as exc:
        return False, str(exc)
    if recorded != actual:
        return False, f"recorded={recorded!r}; actual={actual!r}"
    return True, "source snapshot matches"


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 2:
        print("usage: verify_snapshot.py <shape_artifact_path> <source_root>", file=sys.stderr)
        return 2
    matches, detail = verify_snapshot(Path(args[0]), Path(args[1]))
    if matches:
        print("SNAPSHOT_MATCH: " + detail)
        return 0
    print("SNAPSHOT_MISMATCH: " + detail)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

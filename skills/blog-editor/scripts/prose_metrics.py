#!/usr/bin/env python3
"""Measure structural prose signals without judging technical correctness."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from statistics import median


def _prose_paragraphs(text: str) -> list[str]:
    body = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.DOTALL)
    paragraphs: list[str] = []
    in_code = False
    current: list[str] = []
    for line in body.splitlines():
        if line.strip().startswith("```"):
            if current:
                paragraphs.append(" ".join(current).strip())
                current = []
            in_code = not in_code
            continue
        if in_code or not line.strip() or re.match(r"^#{1,6}\s", line) or re.match(r"^[-*+]\s", line):
            if current:
                paragraphs.append(" ".join(current).strip())
                current = []
            continue
        current.append(line.strip())
    if current:
        paragraphs.append(" ".join(current).strip())
    return [paragraph for paragraph in paragraphs if paragraph]


def _sentence_count(paragraph: str) -> int:
    return max(1, len(re.findall(r"[。！？!?。]", paragraph)))


def measure(path: Path) -> dict[str, int | float]:
    text = path.read_text(encoding="utf-8")
    headings = re.findall(r"^#{1,6}\s+", text, re.MULTILINE)
    paragraphs = _prose_paragraphs(text)
    lengths = [len(paragraph) for paragraph in paragraphs]
    single_sentence = sum(_sentence_count(paragraph) == 1 for paragraph in paragraphs)
    short_threshold = 40
    longest_run = 0
    run = 0
    for length in lengths:
        if length < short_threshold:
            run += 1
            longest_run = max(longest_run, run)
        else:
            run = 0
    prose_chars = sum(lengths)
    return {
        "heading_count": len(headings),
        "heading_density_per_1000_chars": round(len(headings) * 1000 / max(1, prose_chars), 2),
        "paragraph_count": len(paragraphs),
        "single_sentence_paragraph_ratio": round(single_sentence / max(1, len(paragraphs)), 3),
        "median_paragraph_chars": int(median(lengths)) if lengths else 0,
        "consecutive_short_paragraph_runs": longest_run,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Measure Markdown prose structure.")
    parser.add_argument("path", type=Path)
    args = parser.parse_args()
    print(json.dumps(measure(args.path), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

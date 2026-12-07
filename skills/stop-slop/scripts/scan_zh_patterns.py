#!/usr/bin/env python3
"""Flag candidates in editable Chinese prose. Input must exclude protected text."""

import argparse
import json
import re
import sys
from pathlib import Path


RULES = {
    "fish": {
        "hard": r"这(?:条|个)我认|行[，,]\s*我认|我记下了|本鱼|这话我收下了|这句话接得漂亮|声音比刚才稳",
        "soft": r"我认(?!为|识|得)|认你|我跟|不催|说实话|首先|其次",
        "shape-contrast": r"不是[^。！？!?，,]{1,30}[，,。]\s*(?:而)?是|不是[^。！？!?]{1,30}而是|你以为[^。！？!?]{1,40}其实|看似[^。！？!?]{1,40}实则",
        "short-sentence-run": r"(?:^|[。！？!?])\s*((?:[^。！？!?\s]{1,5}。\s*){3,})",
    },
    "fiction": {
        "voice": r"叫得软|尾音发黏|软糯|气音|声音不大[，,]?\s*却",
        "gesture": r"喉结(?:滚动|滚了滚)|指节(?:泛白|发白)",
        "trailer-ending": r"一切才刚刚开始|谁也没有想到[，,]|没人知道[，,]",
    },
}


def scan(text, mode):
    for line_number, line in enumerate(text.splitlines(), 1):
        for family, rules in RULES.items():
            if mode not in ("all", family):
                continue
            strong_hits = []
            for rule, pattern in rules.items():
                for match in re.finditer(pattern, line):
                    group = 1 if rule == "short-sentence-run" else 0
                    start, end = match.span(group)
                    if rule == "hard":
                        strong_hits.append((start, end))
                    if rule == "soft" and any(
                        left <= start and end <= right for left, right in strong_hits
                    ):
                        continue
                    yield {
                        "line": line_number,
                        "column": start + 1,
                        "rule": f"{family}/{rule}",
                        "text": match[group].rstrip(),
                    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", help="UTF-8 plain text file or - for stdin")
    parser.add_argument("--mode", choices=("all", *RULES), default="all")
    args = parser.parse_args()
    try:
        source = (
            sys.stdin.buffer.read().decode("utf-8-sig")
            if args.path == "-"
            else Path(args.path).read_text(encoding="utf-8-sig")
        )
    except (OSError, UnicodeError) as error:
        parser.exit(2, f"{error}\n")
    findings = sorted(scan(source, args.mode), key=lambda hit: (hit["line"], hit["column"]))
    sys.stdout.buffer.write((json.dumps(findings, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()

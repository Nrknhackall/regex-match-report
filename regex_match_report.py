"""Report regular-expression matches with positions and capture groups."""

from __future__ import annotations

import argparse
import bisect
import json
import re
import sys
from pathlib import Path


def report_matches(pattern: str, text: str, ignore_case: bool = False, multiline: bool = False, dotall: bool = False) -> list[dict[str, object]]:
    flags = (re.IGNORECASE if ignore_case else 0) | (re.MULTILINE if multiline else 0) | (re.DOTALL if dotall else 0)
    compiled = re.compile(pattern, flags)
    line_starts = [0] + [index + 1 for index, char in enumerate(text) if char == "\n"]
    reports = []
    for match in compiled.finditer(text):
        start, end = match.span()
        start_line_index = bisect.bisect_right(line_starts, start) - 1
        end_line_index = bisect.bisect_right(line_starts, end) - 1
        groups = []
        for index in range(1, compiled.groups + 1):
            group_start, group_end = match.span(index)
            groups.append({"index": index, "name": next((name for name, number in compiled.groupindex.items() if number == index), None), "text": match.group(index), "start": group_start, "end": group_end})
        reports.append({
            "match": match.group(0),
            "start": start,
            "end": end,
            "line": start_line_index + 1,
            "column": start - line_starts[start_line_index] + 1,
            "endLine": end_line_index + 1,
            "endColumn": end - line_starts[end_line_index] + 1,
            "groups": groups,
        })
    return reports


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Report regex matches, positions, and capture groups as JSON.")
    parser.add_argument("pattern", help="Python regular expression")
    parser.add_argument("file", help="UTF-8 text file, or - for standard input")
    parser.add_argument("-i", "--ignore-case", action="store_true", help="case-insensitive matching")
    parser.add_argument("-m", "--multiline", action="store_true", help="make ^ and $ match line boundaries")
    parser.add_argument("-s", "--dotall", action="store_true", help="allow . to match newline")
    args = parser.parse_args(argv)
    try:
        text = sys.stdin.read() if args.file == "-" else Path(args.file).read_text(encoding="utf-8-sig")
        results = report_matches(args.pattern, text, args.ignore_case, args.multiline, args.dotall)
    except (OSError, UnicodeError, re.error) as exc:
        print(f"regex-match-report: {exc}", file=sys.stderr)
        return 2
    json.dump(results, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

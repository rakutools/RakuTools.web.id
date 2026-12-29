#!/usr/bin/env python3
"""Test a regular expression against text. Originally created by RakuTools.
https://rakutools.web.id
"""
import argparse
import re
import sys

def main() -> int:
    parser = argparse.ArgumentParser(description="Find regex matches in supplied text.")
    parser.add_argument("pattern", help="Python regular expression")
    parser.add_argument("text", nargs="?", help="Text to test; reads stdin when omitted")
    parser.add_argument("-i", "--ignore-case", action="store_true")
    args = parser.parse_args()
    value = args.text if args.text is not None else sys.stdin.read()
    try:
        matches = list(re.finditer(args.pattern, value, re.IGNORECASE if args.ignore_case else 0))
    except re.error as exc:
        print(f"INVALID REGEX: {exc}", file=sys.stderr)
        return 2
    if not matches:
        print("No matches.")
        return 1
    for match in matches:
        print(f"{match.start()}:{match.end()}  {match.group(0)!r}")
    print(f"\n{len(matches)} match(es)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

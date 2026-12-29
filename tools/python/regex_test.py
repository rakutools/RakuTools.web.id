#!/usr/bin/env python3
"""Test a regular expression against text. Originally created by RakuTools.
https://rakutools.web.id
"""

import sys
from cli_ui import ask, ask_yes_no, banner, enable_color_output
import argparse
import re
import sys

def main() -> int:
    enable_color_output()
    banner("Regular Expression Tester", "Find Python regular-expression matches in supplied text.")
    parser = argparse.ArgumentParser(description="Find regex matches in supplied text.")
    parser.add_argument("pattern", help="Python regular expression")
    parser.add_argument("text", nargs="?", help="Text to test; reads stdin when omitted")
    parser.add_argument("-i", "--ignore-case", action="store_true")
    if len(sys.argv) == 1:
            if len(sys.argv) == 1:
                sys.argv.extend([ask("Regular expression"), ask("Text to test")])
                if ask_yes_no("Ignore case?", False):
                    sys.argv.append("--ignore-case")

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

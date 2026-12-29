#!/usr/bin/env python3
"""Display basic text statistics. Originally created by RakuTools.
https://rakutools.web.id
"""

import sys
from cli_ui import ask, ask_yes_no, banner, enable_color_output
import argparse
import sys
from pathlib import Path

def main() -> int:
    enable_color_output()
    banner("Text Statistics", "Count characters, words, lines, and UTF-8 bytes.")
    parser = argparse.ArgumentParser(description="Count characters, words, lines, and UTF-8 bytes.")
    parser.add_argument("file", nargs="?", help="Text file; reads stdin when omitted")
    if len(sys.argv) == 1:
            if len(sys.argv) == 1:
                sys.argv.append(ask("Text file path"))

    args = parser.parse_args()
    try:
        text = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
    except (OSError, UnicodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(f"Characters: {len(text)}")
    print(f"Words:      {len(text.split())}")
    print(f"Lines:      {len(text.splitlines())}")
    print(f"UTF-8 bytes:{len(text.encode('utf-8')):>8}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

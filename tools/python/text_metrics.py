#!/usr/bin/env python3
"""Count characters, words, lines, and UTF-8 bytes.
RakuTools — https://rakutools.web.id
"""
import sys
from cli_ui import banner, enable_color_output, ask
from extra_engine import run_tool

def main():
    enable_color_output()
    banner("Text Metrics", "Count characters, words, lines, and UTF-8 bytes.")
    try:
        return run_tool("text_stats", ask("Input", secret=False))
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

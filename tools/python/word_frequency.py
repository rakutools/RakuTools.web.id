#!/usr/bin/env python3
"""Show the most common words in entered text.
RakuTools — https://rakutools.web.id
"""
import sys
from cli_ui import banner, enable_color_output, ask
from extra_engine import run_tool

def main():
    enable_color_output()
    banner("Word Frequency Counter", "Show the most common words in entered text.")
    try:
        return run_tool("word_frequency", ask("Input", secret=False))
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Count character frequency in entered text.
RakuTools — https://rakutools.web.id
"""
import sys
from cli_ui import banner, enable_color_output, ask
from extra_engine import run_tool

def main():
    enable_color_output()
    banner("Character Frequency Counter", "Count character frequency in entered text.")
    try:
        return run_tool("char_frequency", ask("Input", secret=False))
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Apply the ROT13 substitution transformation.
RakuTools — https://rakutools.web.id
"""
import sys
from cli_ui import banner, enable_color_output, ask
from extra_engine import run_tool

def main():
    enable_color_output()
    banner("ROT13 Converter", "Apply the ROT13 substitution transformation.")
    try:
        secret = False
        value = ask("Input", secret=secret)
        return run_tool("rot13", value)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

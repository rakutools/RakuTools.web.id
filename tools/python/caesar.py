#!/usr/bin/env python3
"""Apply a basic Caesar shift of three positions.
RakuTools — https://rakutools.web.id
"""
import sys
from cli_ui import banner, enable_color_output, ask
from extra_engine import run_tool

def main():
    enable_color_output()
    banner("Caesar Cipher", "Apply a basic Caesar shift of three positions.")
    try:
        secret = False
        value = ask("Input", secret=secret)
        return run_tool("caesar", value)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

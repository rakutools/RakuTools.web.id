#!/usr/bin/env python3
"""Convert six-digit HEX color to RGB and HSL.
RakuTools — https://rakutools.web.id
"""
import sys
from cli_ui import banner, enable_color_output, ask
from extra_engine import run_tool

def main():
    enable_color_output()
    banner("HEX Color Converter", "Convert six-digit HEX color to RGB and HSL.")
    try:
        return run_tool("hex_color", ask("Input", secret=false))
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Convert text into 8-bit binary groups.
RakuTools — https://rakutools.web.id
"""
import sys
from cli_ui import banner, enable_color_output, ask
from extra_engine import run_tool

def main():
    enable_color_output()
    banner("Binary Encoder", "Convert text into 8-bit binary groups.")
    try:
        secret = False
        value = ask("Input", secret=secret)
        return run_tool("binary_encode", value)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Validate JSON and report its top-level type.
RakuTools — https://rakutools.web.id
"""
import sys
from cli_ui import banner, enable_color_output, ask
from extra_engine import run_tool

def main():
    enable_color_output()
    banner("JSON Validator", "Validate JSON and report its top-level type.")
    try:
        return run_tool("json_validate", ask("Input", secret=false))
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Convert a Unix timestamp into UTC date/time.
RakuTools — https://rakutools.web.id
"""
import sys
from cli_ui import banner, enable_color_output, ask
from extra_engine import run_tool

def main():
    enable_color_output()
    banner("Unix Timestamp Converter", "Convert a Unix timestamp into UTC date/time.")
    try:
        return run_tool("timestamp_date", ask("Input", secret=false))
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

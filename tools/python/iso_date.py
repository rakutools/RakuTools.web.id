#!/usr/bin/env python3
"""Parse an ISO-8601 date/time string.
RakuTools — https://rakutools.web.id
"""
import sys
from cli_ui import banner, enable_color_output, ask
from extra_engine import run_tool

def main():
    enable_color_output()
    banner("ISO Date Inspector", "Parse an ISO-8601 date/time string.")
    try:
        return run_tool("iso_date", ask("Input", secret=false))
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

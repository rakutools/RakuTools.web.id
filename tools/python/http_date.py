#!/usr/bin/env python3
"""Parse an HTTP-date and display UTC time
RakuTools — https://rakutools.web.id
"""
import sys
from cli_ui import banner, enable_color_output, ask
from extra_engine import run_tool
def main():
    enable_color_output()
    banner("HTTP Date Parser", "Parse an HTTP-date and display UTC time")
    try: return run_tool("http_date", ask("Input"))
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
if __name__ == "__main__": raise SystemExit(main())

#!/usr/bin/env python3
"""Build a URL-encoded query from key=value lines
RakuTools — https://rakutools.web.id
"""
import sys
from cli_ui import banner, enable_color_output, ask
from extra_engine import run_tool
def main():
    enable_color_output()
    banner("Query String Builder", "Build a URL-encoded query from key=value lines")
    try: return run_tool("query_build", ask("Input"))
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
if __name__ == "__main__": raise SystemExit(main())

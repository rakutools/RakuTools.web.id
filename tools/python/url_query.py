#!/usr/bin/env python3
"""Parse a query string into decoded key/value pairs
RakuTools — https://rakutools.web.id
"""
import sys
from cli_ui import banner, enable_color_output, ask
from extra_engine import run_tool
def main():
    enable_color_output()
    banner("URL Query Parser", "Parse a query string into decoded key/value pairs")
    try: return run_tool("url_query", ask("Input"))
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
if __name__ == "__main__": raise SystemExit(main())

#!/usr/bin/env python3
"""Generate baseline HTTP security headers
RakuTools — https://rakutools.web.id
"""
import sys
from cli_ui import banner, enable_color_output, ask
from extra_engine import run_tool
def main():
    enable_color_output()
    banner("Security Header Template", "Generate baseline HTTP security headers")
    try: return run_tool("security_headers", ask("Input", secret=false))
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
if __name__ == "__main__": raise SystemExit(main())

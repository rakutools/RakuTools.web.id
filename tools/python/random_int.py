#!/usr/bin/env python3
"""Generate a cryptographically secure integer from min|max input
RakuTools — https://rakutools.web.id
"""
import sys
from cli_ui import banner, enable_color_output, ask
from extra_engine import run_tool
def main():
    enable_color_output()
    banner("Secure Random Integer", "Generate a cryptographically secure integer from min|max input")
    try: return run_tool("random_int", ask("Input", secret=false))
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
if __name__ == "__main__": raise SystemExit(main())

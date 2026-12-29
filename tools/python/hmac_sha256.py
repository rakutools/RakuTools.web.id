#!/usr/bin/env python3
"""Calculate HMAC-SHA256 from key|message input
RakuTools — https://rakutools.web.id
"""
import sys
from cli_ui import banner, enable_color_output, ask
from extra_engine import run_tool
def main():
    enable_color_output()
    banner("HMAC-SHA256 Calculator", "Calculate HMAC-SHA256 from key|message input")
    try: return run_tool("hmac_sha256", ask("Input", secret=true))
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
if __name__ == "__main__": raise SystemExit(main())

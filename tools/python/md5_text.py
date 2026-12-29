#!/usr/bin/env python3
"""Calculate an MD5 digest for legacy checksum compatibility only
RakuTools — https://rakutools.web.id
"""
import sys
from cli_ui import banner, enable_color_output, ask
from extra_engine import run_tool
def main():
    enable_color_output()
    banner("MD5 Text Digest", "Calculate an MD5 digest for legacy checksum compatibility only")
    try: return run_tool("md5_text", ask("Input", secret=false))
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
if __name__ == "__main__": raise SystemExit(main())

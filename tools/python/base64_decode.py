#!/usr/bin/env python3
"""Decode Base64 into UTF-8 text.
RakuTools — https://rakutools.web.id
"""
import sys
from cli_ui import banner, enable_color_output, ask
from extra_engine import run_tool

def main():
    enable_color_output()
    banner("Base64 Decoder", "Decode Base64 into UTF-8 text.")
    try:
        return run_tool("base64_decode", ask("Input", secret=false))
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Convert text to lowercase.
RakuTools — https://rakutools.web.id
"""
import sys
from cli_ui import banner, enable_color_output, ask
from extra_engine import run_tool

def main():
    enable_color_output()
    banner("Lowercase Converter", "Convert text to lowercase.")
    try:
        secret = False
        value = ask("Input", secret=secret)
        return run_tool("text_lower", value)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

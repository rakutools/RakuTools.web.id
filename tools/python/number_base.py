#!/usr/bin/env python3
"""Convert integers between binary, octal, decimal, and hexadecimal
RakuTools — https://rakutools.web.id
"""
import sys
from cli_ui import banner, enable_color_output, ask
from extra_engine import run_tool
def main():
    enable_color_output()
    banner("Number Base Converter", "Convert integers between binary, octal, decimal, and hexadecimal")
    try: return run_tool("number_base", ask("Input", secret=false))
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
if __name__ == "__main__": raise SystemExit(main())

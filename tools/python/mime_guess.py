#!/usr/bin/env python3
"""Guess MIME type from a filename
RakuTools — https://rakutools.web.id
"""
import sys
from cli_ui import banner, enable_color_output, ask
from extra_engine import run_tool
def main():
    enable_color_output()
    banner("MIME Type Guesser", "Guess MIME type from a filename")
    try: return run_tool("mime_guess", ask("Input"))
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
if __name__ == "__main__": raise SystemExit(main())

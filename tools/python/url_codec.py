#!/usr/bin/env python3
"""Encode or decode URL components. Originally created by RakuTools.
https://rakutools.web.id
"""

import sys
from cli_ui import ask, ask_yes_no, banner, enable_color_output
import argparse
import sys
from urllib.parse import quote, unquote

def main() -> int:
    enable_color_output()
    banner("URL Component Codec", "Percent-encode or decode a URL component.")
    parser = argparse.ArgumentParser(description="Percent-encode or decode URL components.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("-e", "--encode", action="store_true")
    group.add_argument("-d", "--decode", action="store_true")
    parser.add_argument("text", nargs="?", help="Input; reads stdin when omitted")
    if len(sys.argv) == 1:
            if len(sys.argv) == 1:
                mode = ask("Mode: encode or decode", "encode").lower()
                if mode not in ("encode", "decode"):
                    parser.error("mode must be encode or decode")
                sys.argv.append("--encode" if mode == "encode" else "--decode")
                sys.argv.append(ask("Text to process"))

    args = parser.parse_args()
    value = args.text if args.text is not None else sys.stdin.read()
    print(quote(value, safe="") if args.encode else unquote(value))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Encode or decode URL components. Originally created by RakuTools.
https://rakutools.web.id
"""
import argparse
import sys
from urllib.parse import quote, unquote

def main() -> int:
    parser = argparse.ArgumentParser(description="Percent-encode or decode URL components.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("-e", "--encode", action="store_true")
    group.add_argument("-d", "--decode", action="store_true")
    parser.add_argument("text", nargs="?", help="Input; reads stdin when omitted")
    args = parser.parse_args()
    value = args.text if args.text is not None else sys.stdin.read()
    print(quote(value, safe="") if args.encode else unquote(value))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Encode or decode Base64 text. Originally created by RakuTools.
https://rakutools.web.id
"""
import argparse
import base64
import binascii
import sys

def main() -> int:
    parser = argparse.ArgumentParser(description="Encode text to Base64 or decode Base64 to text.")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("-e", "--encode", action="store_true")
    mode.add_argument("-d", "--decode", action="store_true")
    parser.add_argument("text", nargs="?", help="Input text; reads stdin when omitted")
    args = parser.parse_args()
    value = args.text if args.text is not None else sys.stdin.read()
    try:
        if args.encode:
            result = base64.b64encode(value.encode("utf-8")).decode("ascii")
        else:
            result = base64.b64decode(value.strip(), validate=True).decode("utf-8")
        print(result)
        return 0
    except (binascii.Error, UnicodeDecodeError) as exc:
        print(f"ERROR: invalid Base64 or non-UTF-8 decoded data: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

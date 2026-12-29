#!/usr/bin/env python3
"""Encode or decode Base64 text. Originally created by RakuTools.
https://rakutools.web.id
"""

import sys
from cli_ui import ask, ask_yes_no, banner, enable_color_output
import argparse
import base64
import binascii
import sys

def main() -> int:
    enable_color_output()
    banner("Base64 Encoder / Decoder", "Encode UTF-8 text to Base64 or decode Base64 text.")
    parser = argparse.ArgumentParser(description="Encode text to Base64 or decode Base64 to text.")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("-e", "--encode", action="store_true")
    mode.add_argument("-d", "--decode", action="store_true")
    parser.add_argument("text", nargs="?", help="Input text; reads stdin when omitted")
    if len(sys.argv) == 1:
            if len(sys.argv) == 1:
                mode = ask("Mode: encode or decode", "encode").lower()
                if mode not in ("encode", "decode"):
                    parser.error("mode must be encode or decode")
                sys.argv.append("--encode" if mode == "encode" else "--decode")
                sys.argv.append(ask("Text to process"))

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

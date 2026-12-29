#!/usr/bin/env python3
"""Decode JWT header and payload without verifying its signature.
Originally created by RakuTools. https://rakutools.web.id
"""

import sys
from cli_ui import ask, ask_yes_no, banner, enable_color_output
import argparse
import base64
import json
import sys

def decode_segment(segment: str):
    padded = segment + "=" * (-len(segment) % 4)
    return json.loads(base64.urlsafe_b64decode(padded.encode("ascii")))

def main() -> int:
    enable_color_output()
    banner("JWT Decoder", "Decode JWT header and payload locally; signature is not verified.")
    parser = argparse.ArgumentParser(description="Decode JWT JSON sections locally; does NOT verify signatures.")
    parser.add_argument("token", nargs="?", help="JWT; reads stdin when omitted")
    if len(sys.argv) == 1:
            if len(sys.argv) == 1:
                sys.argv.append(ask("JWT token (input is hidden)", secret=True))

    args = parser.parse_args()
    token = (args.token if args.token is not None else sys.stdin.read()).strip()
    parts = token.split(".")
    if len(parts) != 3:
        print("ERROR: expected a three-part JWT.", file=sys.stderr)
        return 1
    try:
        header = decode_segment(parts[0])
        payload = decode_segment(parts[1])
        print("Header:")
        print(json.dumps(header, indent=2, ensure_ascii=False))
        print("\nPayload:")
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        print("\nWARNING: signature is NOT verified. Decoded claims are untrusted.")
        return 0
    except (ValueError, UnicodeError, json.JSONDecodeError) as exc:
        print(f"ERROR: unable to decode JWT: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

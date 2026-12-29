#!/usr/bin/env python3
"""Calculate SHA-256, SHA-512, and BLAKE2b text digests. Originally created by RakuTools. https://rakutools.web.id"""
import re
import sys
from cli_ui import ask, banner, enable_color_output

def main():
    enable_color_output()
    banner("Text Hash Calculator", "Calculate SHA-256, SHA-512, and BLAKE2b text digests.")
    try:
        import hashlib; value=ask('Text to hash').encode('utf-8'); [print(name+':',fn(value).hexdigest()) for name,fn in [('SHA-256',hashlib.sha256),('SHA-512',hashlib.sha512),('BLAKE2b',hashlib.blake2b)]]
        print("\nRakuTools • https://rakutools.web.id")
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

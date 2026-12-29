#!/usr/bin/env python3
"""Generate UUIDv4 identifiers using secure randomness. Originally created by RakuTools. https://rakutools.web.id"""
import re
import sys
from cli_ui import ask, banner, enable_color_output

def main():
    enable_color_output()
    banner("UUID Generator", "Generate UUIDv4 identifiers using secure randomness.")
    try:
        import uuid; n=int(ask('How many UUIDs','1')); print('\n'.join(str(uuid.uuid4()) for _ in range(max(1,min(n,1000)))))
        print("\nRakuTools • https://rakutools.web.id")
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Validate, pretty-print, or minify JSON. Originally created by RakuTools.
https://rakutools.web.id
"""
import argparse
import json
import sys
from pathlib import Path

def main() -> int:
    parser = argparse.ArgumentParser(description="Validate and format JSON from a file or stdin.")
    parser.add_argument("file", nargs="?", help="JSON file; reads stdin when omitted")
    parser.add_argument("--minify", action="store_true", help="Output compact JSON")
    parser.add_argument("--sort-keys", action="store_true", help="Sort object keys")
    args = parser.parse_args()

    try:
        raw = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
        value = json.loads(raw)
        if args.minify:
            output = json.dumps(value, separators=(",", ":"), ensure_ascii=False, sort_keys=args.sort_keys)
        else:
            output = json.dumps(value, indent=2, ensure_ascii=False, sort_keys=args.sort_keys)
        print(output)
        return 0
    except FileNotFoundError:
        print(f"ERROR: file not found: {args.file}", file=sys.stderr)
    except json.JSONDecodeError as exc:
        print(f"INVALID JSON at line {exc.lineno}, column {exc.colno}: {exc.msg}", file=sys.stderr)
    except OSError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
    return 1

if __name__ == "__main__":
    raise SystemExit(main())

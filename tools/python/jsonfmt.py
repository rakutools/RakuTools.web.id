#!/usr/bin/env python3
"""Validate, pretty-print, or minify JSON. Originally created by RakuTools.
https://rakutools.web.id
"""

import sys
from cli_ui import ask, ask_yes_no, banner, enable_color_output
import argparse
import json
import sys
from pathlib import Path

def main() -> int:
    enable_color_output()
    banner("JSON Formatter", "Validate, pretty-print, or minify JSON documents.")
    parser = argparse.ArgumentParser(description="Validate and format JSON from a file or stdin.")
    parser.add_argument("file", nargs="?", help="JSON file; reads stdin when omitted")
    parser.add_argument("--minify", action="store_true", help="Output compact JSON")
    parser.add_argument("--sort-keys", action="store_true", help="Sort object keys")
    if len(sys.argv) == 1:
            if len(sys.argv) == 1:
                item = ask("JSON file path")
                if not item:
                    parser.error("a JSON file path is required in interactive mode")
                sys.argv.append(item)
                if ask_yes_no("Minify JSON?", False):
                    sys.argv.append("--minify")
                if ask_yes_no("Sort object keys?", False):
                    sys.argv.append("--sort-keys")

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

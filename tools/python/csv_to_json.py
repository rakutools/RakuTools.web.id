#!/usr/bin/env python3
"""Convert CSV files to JSON. Originally created by RakuTools.
https://rakutools.web.id
"""
import argparse
import csv
import json
import sys
from pathlib import Path

def main() -> int:
    parser = argparse.ArgumentParser(description="Convert a CSV file to a JSON array of objects.")
    parser.add_argument("file", help="Input CSV file with a header row")
    parser.add_argument("-o", "--output", help="Output JSON file; stdout when omitted")
    args = parser.parse_args()
    try:
        with Path(args.file).open("r", encoding="utf-8-sig", newline="") as stream:
            rows = list(csv.DictReader(stream))
        rendered = json.dumps(rows, ensure_ascii=False, indent=2) + "\n"
        if args.output:
            Path(args.output).write_text(rendered, encoding="utf-8")
        else:
            sys.stdout.write(rendered)
        return 0
    except (OSError, csv.Error) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

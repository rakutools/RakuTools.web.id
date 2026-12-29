#!/usr/bin/env python3
"""Convert CSV files to JSON. Originally created by RakuTools.
https://rakutools.web.id
"""

import sys
from cli_ui import ask, ask_yes_no, banner, enable_color_output
import argparse
import csv
import json
import sys
from pathlib import Path

def main() -> int:
    enable_color_output()
    banner("CSV to JSON Converter", "Convert a CSV file with a header row into a JSON array.")
    parser = argparse.ArgumentParser(description="Convert a CSV file to a JSON array of objects.")
    parser.add_argument("file", help="Input CSV file with a header row")
    parser.add_argument("-o", "--output", help="Output JSON file; stdout when omitted")
    if len(sys.argv) == 1:
            if len(sys.argv) == 1:
                source = ask("Input CSV file path")
                sys.argv.append(source)
                if ask_yes_no("Save output to a JSON file?", True):
                    sys.argv.extend(["--output", ask("Output JSON file path", "output.json")])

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

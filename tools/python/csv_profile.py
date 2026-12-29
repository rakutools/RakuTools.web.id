#!/usr/bin/env python3
"""Summarize CSV row counts, empty cells, and distinct values per column. Originally created by RakuTools. https://rakutools.web.id"""
import re
import sys
from cli_ui import ask, banner, enable_color_output

def main():
    enable_color_output()
    banner("CSV Profiler", "Summarize CSV row counts, empty cells, and distinct values per column.")
    try:
        import csv; from pathlib import Path; p=Path(ask('CSV file')).expanduser(); f=p.open(encoding='utf-8-sig',newline=''); reader=csv.DictReader(f); headers=reader.fieldnames or []; rows=list(reader); print('Rows:',len(rows),'Columns:',len(headers)); [print(f'{h}: empty={sum(r.get(h,"")=="" for r in rows)}, distinct={len({r.get(h,"") for r in rows})}') for h in headers]; f.close()
        print("\nRakuTools • https://rakutools.web.id")
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

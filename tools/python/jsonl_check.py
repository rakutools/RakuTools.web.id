#!/usr/bin/env python3
"""Validate JSONL records and report malformed line numbers. Originally created by RakuTools. https://rakutools.web.id"""
import re
import sys
from cli_ui import ask, banner, enable_color_output

def main():
    enable_color_output()
    banner("JSON Lines Validator", "Validate JSONL records and report malformed line numbers.")
    try:
        import json; from pathlib import Path; p=Path(ask('JSONL file')).expanduser(); rows=p.read_text(encoding='utf-8').splitlines(); errors=[(i,e.msg) for i,line in enumerate(rows,1) if line.strip() for e in ([None] if False else [])]; results=[(i,line) for i,line in enumerate(rows,1) if line.strip()]; invalid=[]; exec("for i,line in results:\n try: json.loads(line)\n except json.JSONDecodeError as e: invalid.append((i,e.msg))"); [print('ERROR line',i,msg) for i,msg in invalid]; print('Records:',len(results),'Valid:',len(results)-len(invalid),'Invalid:',len(invalid))
        print("\nRakuTools • https://rakutools.web.id")
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

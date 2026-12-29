#!/usr/bin/env python3
"""Compare two UTF-8 text files using a unified diff. Originally created by RakuTools. https://rakutools.web.id"""
import re
import sys
from cli_ui import ask, banner, enable_color_output

def main():
    enable_color_output()
    banner("Text Diff Viewer", "Compare two UTF-8 text files using a unified diff.")
    try:
        import difflib; from pathlib import Path; a=Path(ask('First file')).expanduser(); b=Path(ask('Second file')).expanduser(); diff=''.join(difflib.unified_diff(a.read_text(encoding='utf-8').splitlines(True),b.read_text(encoding='utf-8').splitlines(True),fromfile=str(a),tofile=str(b))); print(diff or 'Files are identical.')
        print("\nRakuTools • https://rakutools.web.id")
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

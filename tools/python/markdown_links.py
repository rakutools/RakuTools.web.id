#!/usr/bin/env python3
"""Extract Markdown link destinations from a local file; does not fetch URLs. Originally created by RakuTools. https://rakutools.web.id"""
import re
import sys
from cli_ui import ask, banner, enable_color_output

def main():
    enable_color_output()
    banner("Markdown Link Extractor", "Extract Markdown link destinations from a local file; does not fetch URLs.")
    try:
        from pathlib import Path; content=Path(ask('Markdown file')).expanduser().read_text(encoding='utf-8'); links=re.findall(r'!?\[[^\]]*\]\(([^)\s]+)(?:\s+[^)]*)?\)',content); [print(f'{i}. {u}') for i,u in enumerate(links,1)]; print('Links found:',len(links))
        print("\nRakuTools • https://rakutools.web.id")
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Count common severity labels in a local text log. Originally created by RakuTools. https://rakutools.web.id"""
import re
import sys
from cli_ui import ask, banner, enable_color_output

def main():
    enable_color_output()
    banner("Log Pattern Analyzer", "Count common severity labels in a local text log.")
    try:
        from pathlib import Path; lines=Path(ask('Log file')).expanduser().read_text(encoding='utf-8',errors='replace').upper().splitlines(); terms=['CRITICAL','ERROR','WARN','WARNING','INFO','DEBUG']; [print(f'{t}: {sum(t in line for line in lines)}') for t in terms]
        print("\nRakuTools • https://rakutools.web.id")
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

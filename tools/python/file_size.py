#!/usr/bin/env python3
"""Show file size in bytes and human-readable units. Originally created by RakuTools. https://rakutools.web.id"""
import re
import sys
from cli_ui import ask, banner, enable_color_output

def main():
    enable_color_output()
    banner("File Size Analyzer", "Show file size in bytes and human-readable units.")
    try:
        from pathlib import Path; p=Path(ask('File path')).expanduser(); size=float(p.stat().st_size); unit='B'; exec("for u in ['B','KiB','MiB','GiB','TiB']:\n if size<1024 or u=='TiB': unit=u; break\n size/=1024\n unit=u"); print('File:',p,'\nBytes:',p.stat().st_size,f'\nHuman size: {size:.2f} {unit}')
        print("\nRakuTools • https://rakutools.web.id")
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

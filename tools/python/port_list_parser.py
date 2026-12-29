#!/usr/bin/env python3
"""Normalize port lists and ranges; performs no network scan. Originally created by RakuTools. https://rakutools.web.id"""
import re
import sys
from cli_ui import ask, banner, enable_color_output

def main():
    enable_color_output()
    banner("Port List Normalizer", "Normalize port lists and ranges; performs no network scan.")
    try:
        parts=ask('Ports/ranges (22,80,443,8000-8010)').split(','); ports=sorted({n for p in parts for n in (range(int(p.split('-')[0]),int(p.split('-')[1])+1) if '-' in p else [int(p)])}); (_ for _ in ()).throw(ValueError('Port out of range')) if not ports or ports[0]<1 or ports[-1]>65535 else None; print('Ports:',', '.join(map(str,ports)),'\nCount:',len(ports))
        print("\nRakuTools • https://rakutools.web.id")
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

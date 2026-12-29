#!/usr/bin/env python3
"""Encode or decode HTML entities. Originally created by RakuTools. https://rakutools.web.id"""
import re
import sys
from cli_ui import ask, banner, enable_color_output

def main():
    enable_color_output()
    banner("HTML Entity Codec", "Encode or decode HTML entities.")
    try:
        import html; mode=ask('Mode: encode or decode','encode').lower(); value=ask('Text'); print(html.escape(value,quote=True) if mode=='encode' else html.unescape(value) if mode=='decode' else 'Invalid mode')
        print("\nRakuTools • https://rakutools.web.id")
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

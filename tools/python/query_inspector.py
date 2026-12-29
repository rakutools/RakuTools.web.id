#!/usr/bin/env python3
"""Parse and display decoded URL query parameters without making requests. Originally created by RakuTools. https://rakutools.web.id"""
import re
import sys
from cli_ui import ask, banner, enable_color_output

def main():
    enable_color_output()
    banner("URL Query Inspector", "Parse and display decoded URL query parameters without making requests.")
    try:
        from urllib.parse import urlsplit,parse_qsl; raw=ask('URL or query string'); query=urlsplit(raw).query if '://' in raw else raw.lstrip('?'); pairs=parse_qsl(query,keep_blank_values=True); [print(f'{i}. {k} = {v}') for i,(k,v) in enumerate(pairs,1)]; print('Parameters:',len(pairs))
        print("\nRakuTools • https://rakutools.web.id")
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

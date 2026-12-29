#!/usr/bin/env python3
"""Convert Unix timestamps and ISO-8601 dates. Originally created by RakuTools. https://rakutools.web.id"""
import re
import sys
from cli_ui import ask, banner, enable_color_output

def main():
    enable_color_output()
    banner("Unix Timestamp Converter", "Convert Unix timestamps and ISO-8601 dates.")
    try:
        import datetime; mode=ask('Mode: 1=timestamp to date, 2=ISO date to timestamp','1'); dt=datetime.datetime.fromtimestamp(float(ask('Unix timestamp')),datetime.timezone.utc) if mode=='1' else datetime.datetime.fromisoformat(ask('ISO-8601 date')); print('UTC:',dt.isoformat(),'\nLocal:',dt.astimezone().isoformat()) if mode=='1' else print('Unix:',int(dt.timestamp()))
        print("\nRakuTools • https://rakutools.web.id")
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

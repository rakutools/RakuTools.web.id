#!/usr/bin/env python3
"""Check basic five-field numeric cron syntax; does not schedule jobs. Originally created by RakuTools. https://rakutools.web.id"""
import re
import sys
from cli_ui import ask, banner, enable_color_output

def main():
    enable_color_output()
    banner("Cron Expression Helper", "Check basic five-field numeric cron syntax; does not schedule jobs.")
    try:
        fields=ask('Cron expression','*/5 * * * *').split(); labels=['Minute','Hour','Day of month','Month','Day of week']; (_ for _ in ()).throw(ValueError('Expected five fields')) if len(fields)!=5 else None; [print(f'{k}: {v}') for k,v in zip(labels,fields) if re.fullmatch(r'[0-9*/?,\-]+',v)]; (_ for _ in ()).throw(ValueError('Unsupported cron syntax')) if any(not re.fullmatch(r'[0-9*/?,\-]+',v) for v in fields) else print('Basic syntax accepted; range semantics are not evaluated.')
        print("\nRakuTools • https://rakutools.web.id")
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""List environment variable names and mask likely sensitive values. Originally created by RakuTools. https://rakutools.web.id"""
import re
import sys
from cli_ui import ask, banner, enable_color_output

def main():
    enable_color_output()
    banner("Environment Variable Auditor", "List environment variable names and mask likely sensitive values.")
    try:
        import os; [print(f'{k}='+('[REDACTED]' if any(x in k.lower() for x in ['key','token','secret','pass','pwd','auth']) else (v[:3]+'…' if len(v)>24 else v))) for k,v in sorted(os.environ.items())]; print('Masking is heuristic; review before sharing.')
        print("\nRakuTools • https://rakutools.web.id")
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

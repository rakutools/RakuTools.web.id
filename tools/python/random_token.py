#!/usr/bin/env python3
"""Generate URL-safe random tokens using Python secrets. Originally created by RakuTools. https://rakutools.web.id"""
import re
import sys
from cli_ui import ask, banner, enable_color_output

def main():
    enable_color_output()
    banner("Secure Token Generator", "Generate URL-safe random tokens using Python secrets.")
    try:
        import secrets; n=int(ask('Entropy bytes (16-128)','32')); print('Token:',secrets.token_urlsafe(n)) if 16<=n<=128 else (_ for _ in ()).throw(ValueError('Choose 16-128 bytes'))
        print("\nRakuTools • https://rakutools.web.id")
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Calculate an HMAC-SHA256 digest for a message and secret key. Originally created by RakuTools. https://rakutools.web.id"""
import re
import sys
from cli_ui import ask, banner, enable_color_output

def main():
    enable_color_output()
    banner("HMAC-SHA256 Calculator", "Calculate an HMAC-SHA256 digest for a message and secret key.")
    try:
        import hmac,hashlib; key=ask('Secret key',secret=True).encode(); msg=ask('Message').encode(); print('HMAC-SHA256:',hmac.new(key,msg,hashlib.sha256).hexdigest())
        print("\nRakuTools • https://rakutools.web.id")
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

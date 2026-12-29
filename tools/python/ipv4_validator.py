#!/usr/bin/env python3
"""Validate an IP literal and display address classifications. Originally created by RakuTools. https://rakutools.web.id"""
import re
import sys
from cli_ui import ask, banner, enable_color_output

def main():
    enable_color_output()
    banner("IP Address Validator", "Validate an IP literal and display address classifications.")
    try:
        import ipaddress; ip=ipaddress.ip_address(ask('IP address')); print('\n'.join(f'{k}: {getattr(ip,k)}' for k in ['version','compressed','is_private','is_global','is_loopback','is_multicast','is_reserved']))
        print("\nRakuTools • https://rakutools.web.id")
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

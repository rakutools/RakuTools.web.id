#!/usr/bin/env python3
"""Inspect IPv4/IPv6 CIDR network details. Originally created by RakuTools. https://rakutools.web.id"""
import re
import sys
from cli_ui import ask, banner, enable_color_output

def main():
    enable_color_output()
    banner("IP Subnet Calculator", "Inspect IPv4/IPv6 CIDR network details.")
    try:
        import ipaddress; net=ipaddress.ip_interface(ask('IP address or CIDR','192.168.1.10/24')).network; print('\n'.join(f'{k}: {getattr(net,k)}' for k in ['version','network_address','netmask','prefixlen','num_addresses'])); print('Broadcast:',net.broadcast_address) if net.version==4 else None
        print("\nRakuTools • https://rakutools.web.id")
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Resolve DNS records using the system resolver. Originally created by RakuTools.
https://rakutools.web.id
"""
import argparse
import socket
import sys

def main() -> int:
    parser = argparse.ArgumentParser(description="Resolve a hostname using the operating system resolver.")
    parser.add_argument("hostname", help="Hostname to resolve")
    args = parser.parse_args()
    try:
        results = sorted({(item[4][0], item[0]) for item in socket.getaddrinfo(args.hostname, None)})
        if not results:
            print("No addresses returned.")
            return 1
        for address, family in results:
            kind = "IPv6" if family == socket.AF_INET6 else "IPv4" if family == socket.AF_INET else str(family)
            print(f"{kind}\t{address}")
        return 0
    except socket.gaierror as exc:
        print(f"DNS lookup failed: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

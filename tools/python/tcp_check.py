#!/usr/bin/env python3
"""Check one TCP host:port for connectivity. Use only on systems you are authorized to test.
Originally created by RakuTools. https://rakutools.web.id
"""
import argparse
import socket
import sys

def main() -> int:
    parser = argparse.ArgumentParser(description="Attempt one TCP connection to a specified host and port.")
    parser.add_argument("host", help="Hostname or IP address")
    parser.add_argument("port", type=int, help="TCP port (1-65535)")
    parser.add_argument("--timeout", type=float, default=3.0, help="Connection timeout in seconds (default: 3)")
    args = parser.parse_args()

    if not 1 <= args.port <= 65535:
        parser.error("port must be between 1 and 65535")
    if not 0.1 <= args.timeout <= 15:
        parser.error("timeout must be between 0.1 and 15 seconds")

    try:
        with socket.create_connection((args.host, args.port), timeout=args.timeout):
            print(f"OPEN: {args.host}:{args.port} accepts a TCP connection")
            return 0
    except socket.timeout:
        print(f"TIMEOUT: no connection response from {args.host}:{args.port}")
        return 2
    except OSError as exc:
        print(f"CLOSED/UNREACHABLE: {args.host}:{args.port} ({exc})")
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

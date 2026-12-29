#!/usr/bin/env python3
"""Inspect a server TLS certificate. Only connect to authorized hosts.
Originally created by RakuTools. https://rakutools.web.id
"""

import sys
from cli_ui import ask, ask_yes_no, banner, enable_color_output
import argparse
import socket
import ssl
from datetime import datetime, timezone

def main() -> int:
    enable_color_output()
    banner("TLS Certificate Inspector", "Inspect the TLS certificate presented by an authorized server.")
    parser = argparse.ArgumentParser(description="Connect once and display basic TLS certificate details.")
    parser.add_argument("hostname")
    parser.add_argument("--port", type=int, default=443)
    parser.add_argument("--timeout", type=float, default=5.0)
    if len(sys.argv) == 1:
            if len(sys.argv) == 1:
                sys.argv.append(ask("Authorized hostname"))
                sys.argv.extend(["--port", ask("TLS port", "443"), "--timeout", ask("Timeout in seconds", "5")])

    args = parser.parse_args()
    if not 1 <= args.port <= 65535:
        parser.error("port must be between 1 and 65535")
    if not 0.2 <= args.timeout <= 15:
        parser.error("timeout must be between 0.2 and 15 seconds")
    context = ssl.create_default_context()
    try:
        with socket.create_connection((args.hostname, args.port), timeout=args.timeout) as raw:
            with context.wrap_socket(raw, server_hostname=args.hostname) as conn:
                cert = conn.getpeercert()
                print(f"Host:        {args.hostname}:{args.port}")
                print(f"TLS version: {conn.version()}")
                print(f"Cipher:      {conn.cipher()[0] if conn.cipher() else 'unknown'}")
                print(f"Subject:     {cert.get('subject', ())}")
                print(f"Issuer:      {cert.get('issuer', ())}")
                print(f"Not before:  {cert.get('notBefore', 'unknown')}")
                print(f"Not after:   {cert.get('notAfter', 'unknown')}")
                expiry = cert.get("notAfter")
                if expiry:
                    dt = datetime.strptime(expiry, "%b %d %H:%M:%S %Y %Z").replace(tzinfo=timezone.utc)
                    remaining = (dt - datetime.now(timezone.utc)).days
                    print(f"Days left:   {remaining}")
                return 0
    except (OSError, ssl.SSLError, ValueError) as exc:
        print(f"TLS inspection failed: {exc}")
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

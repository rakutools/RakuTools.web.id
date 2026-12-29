#!/usr/bin/env python3
"""Perform a PTR lookup for an IP address.
RakuTools — https://rakutools.web.id
"""
import sys
from cli_ui import banner, enable_color_output, ask
from extra_engine import run_tool

def main():
    enable_color_output()
    banner("Reverse DNS Resolver", "Perform a PTR lookup for an IP address.")
    try:
        return run_tool("reverse_dns", ask("Input", secret=false))
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

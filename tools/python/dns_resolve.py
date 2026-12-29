#!/usr/bin/env python3
"""Resolve a hostname using the system resolver.
RakuTools — https://rakutools.web.id
"""
import sys
from cli_ui import banner, enable_color_output, ask
from extra_engine import run_tool

def main():
    enable_color_output()
    banner("DNS Resolver", "Resolve a hostname using the system resolver.")
    try:
        return run_tool("dns_resolve", ask("Input", secret=false))
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

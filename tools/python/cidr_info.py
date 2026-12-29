#!/usr/bin/env python3
"""Display network details for an IPv4 or IPv6 CIDR.
RakuTools — https://rakutools.web.id
"""
import sys
from cli_ui import banner, enable_color_output, ask
from extra_engine import run_tool

def main():
    enable_color_output()
    banner("CIDR Inspector", "Display network details for an IPv4 or IPv6 CIDR.")
    try:
        return run_tool("cidr_info", ask("Input", secret=false))
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

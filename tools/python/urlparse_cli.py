#!/usr/bin/env python3
"""Inspect and normalize URL components without making network requests.
Originally created by RakuTools. https://rakutools.web.id
"""

import sys
from cli_ui import ask, ask_yes_no, banner, enable_color_output
import argparse
from urllib.parse import urlsplit, urlunsplit

def main() -> int:
    enable_color_output()
    banner("URL Parser", "Inspect URL components locally without sending a network request.")
    parser = argparse.ArgumentParser(description="Parse a URL and display its components. No HTTP request is sent.")
    parser.add_argument("url", help="URL to inspect")
    if len(sys.argv) == 1:
            if len(sys.argv) == 1:
                sys.argv.append(ask("HTTP or HTTPS URL"))

    args = parser.parse_args()

    try:
        parts = urlsplit(args.url.strip())
        if parts.scheme.lower() not in {"http", "https"} or not parts.hostname:
            parser.error("provide an absolute HTTP or HTTPS URL with a hostname")
        try:
            port = parts.port
        except ValueError as exc:
            parser.error(str(exc))
        normalized = urlunsplit((parts.scheme.lower(), parts.netloc, parts.path or "/", parts.query, parts.fragment))
        print(f"Normalized: {normalized}")
        print(f"Scheme:     {parts.scheme.lower()}")
        print(f"Hostname:   {parts.hostname}")
        print(f"Port:       {port if port is not None else '(default)'}")
        print(f"Path:       {parts.path or '/'}")
        print(f"Query:      {parts.query or '(none)'}")
        print(f"Fragment:   {parts.fragment or '(none)'}")
        return 0
    except ValueError as exc:
        print(f"ERROR: {exc}")
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

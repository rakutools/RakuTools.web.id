#!/usr/bin/env python3
"""Fetch and display HTTP response headers. Use only against authorized targets.
Originally created by RakuTools. https://rakutools.web.id
"""

import sys
from cli_ui import ask, ask_yes_no, banner, enable_color_output
import argparse
import urllib.error
import urllib.request

def main() -> int:
    enable_color_output()
    banner("HTTP Response Headers", "Send one HEAD request and display the HTTP response headers.")
    parser = argparse.ArgumentParser(description="Send one HEAD request and display response headers.")
    parser.add_argument("url", help="HTTP or HTTPS URL")
    parser.add_argument("--timeout", type=float, default=8.0)
    if len(sys.argv) == 1:
            if len(sys.argv) == 1:
                sys.argv.append(ask("HTTP or HTTPS URL"))
                sys.argv.extend(["--timeout", ask("Timeout in seconds", "8")])

    args = parser.parse_args()
    if not args.url.startswith(("http://", "https://")):
        parser.error("URL must begin with http:// or https://")
    if not 0.2 <= args.timeout <= 20:
        parser.error("timeout must be between 0.2 and 20 seconds")
    request = urllib.request.Request(args.url, method="HEAD", headers={"User-Agent": "RakuTools-HTTP-Headers/1.0"})
    try:
        with urllib.request.urlopen(request, timeout=args.timeout) as response:
            print(f"HTTP {response.status} {response.reason}")
            for key, value in response.headers.items():
                print(f"{key}: {value}")
            return 0
    except urllib.error.HTTPError as exc:
        print(f"HTTP {exc.code} {exc.reason}")
        for key, value in exc.headers.items():
            print(f"{key}: {value}")
        return 0
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        print(f"Request failed: {exc}")
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

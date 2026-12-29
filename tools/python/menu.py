#!/usr/bin/env python3
"""Interactive launcher for the RakuTools Python CLI collection.
RakuTools — https://rakutools.web.id
"""
import subprocess
import sys
from pathlib import Path
from cli_ui import C, paint, banner, ask, enable_color_output

TOOLS = [
    ("1", "SHA-256 File Checker", "sha256sum.py"),
    ("2", "JSON Formatter", "jsonfmt.py"),
    ("3", "Secure Password Generator", "password_gen.py"),
    ("4", "URL Parser", "urlparse_cli.py"),
    ("5", "TCP Connectivity Checker", "tcp_check.py"),
    ("6", "Base64 Encoder / Decoder", "base64_tool.py"),
    ("7", "URL Component Codec", "url_codec.py"),
    ("8", "Text Statistics", "text_stats.py"),
    ("9", "CSV to JSON Converter", "csv_to_json.py"),
    ("10", "Regular Expression Tester", "regex_test.py"),
    ("11", "DNS Lookup", "dns_lookup.py"),
    ("12", "TLS Certificate Inspector", "tls_inspect.py"),
    ("13", "HTTP Response Headers", "http_headers.py"),
    ("14", "JWT Decoder", "jwt_decode.py"),
    ("15", "Duplicate File Finder", "duplicate_files.py"),
]

def main() -> int:
    enable_color_output()
    root = Path(__file__).resolve().parent
    while True:
        banner("FREE PYTHON CLI COLLECTION", "Choose a utility to launch")
        for number, title, filename in TOOLS:
            print(f"  {paint(number.rjust(2), C.GREEN)}  {title}")
        print(f"  {paint('q', C.YELLOW)}   Exit")
        choice = ask("Select a tool")
        if choice.lower() in ("q", "quit", "exit"):
            print(paint("RakuTools session closed.", C.DIM))
            return 0
        selected = next((item for item in TOOLS if item[0] == choice), None)
        if selected is None:
            print(paint("Invalid selection. Choose a listed number.", C.RED))
            continue
        script = root / selected[2]
        print(paint(f"\nLaunching {selected[1]}...\n", C.BLUE))
        result = subprocess.run([sys.executable, str(script)])
        print(paint(f"\nExit code: {result.returncode}", C.DIM))
        if ask("Return to the tool menu? (y/n)", "y").lower() not in ("y", "yes"):
            return result.returncode

if __name__ == "__main__":
    raise SystemExit(main())

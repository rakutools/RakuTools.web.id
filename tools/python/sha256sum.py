#!/usr/bin/env python3
"""Calculate SHA-256 hashes for files. Originally created by RakuTools.
https://rakutools.web.id
"""

import sys
from cli_ui import ask, ask_yes_no, banner, enable_color_output
import argparse
import hashlib
from pathlib import Path

def digest_file(path: Path, chunk_size: int = 1024 * 1024) -> str:
    hasher = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(chunk_size), b""):
            hasher.update(chunk)
    return hasher.hexdigest()

def main() -> int:
    enable_color_output()
    banner("SHA-256 File Checker", "Calculate SHA-256 fingerprints for one or more files.")
    parser = argparse.ArgumentParser(description="Calculate SHA-256 hashes for one or more files.")
    parser.add_argument("files", nargs="+", type=Path, help="Files to hash")
    if len(sys.argv) == 1:
            if len(sys.argv) == 1:
                while True:
                    item = ask("File path (blank to finish)")
                    if not item:
                        break
                    sys.argv.append(item)
                if len(sys.argv) == 1:
                    parser.error("at least one file path is required")

    args = parser.parse_args()
    failed = False
    for path in args.files:
        if not path.is_file():
            print(f"ERROR: not a file: {path}")
            failed = True
            continue
        try:
            print(f"{digest_file(path)}  {path}")
        except OSError as exc:
            print(f"ERROR: {path}: {exc}")
            failed = True
    return 1 if failed else 0

if __name__ == "__main__":
    raise SystemExit(main())

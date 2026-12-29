#!/usr/bin/env python3
"""Find duplicate files by SHA-256. Read-only; does not delete files.
Originally created by RakuTools. https://rakutools.web.id
"""

import sys
from cli_ui import ask, ask_yes_no, banner, enable_color_output
import argparse
import hashlib
from pathlib import Path
from collections import defaultdict

def hash_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main() -> int:
    enable_color_output()
    banner("Duplicate File Finder", "Find identical files by SHA-256 without deleting or modifying files.")
    parser = argparse.ArgumentParser(description="Find duplicate files under a directory without modifying them.")
    parser.add_argument("directory", type=Path)
    if len(sys.argv) == 1:
            if len(sys.argv) == 1:
                sys.argv.append(ask("Directory to scan"))

    args = parser.parse_args()
    if not args.directory.is_dir():
        parser.error("directory does not exist or is not a directory")
    by_size = defaultdict(list)
    for path in args.directory.rglob("*"):
        try:
            if path.is_file():
                by_size[path.stat().st_size].append(path)
        except OSError as exc:
            print(f"SKIP {path}: {exc}")
    found = False
    for paths in by_size.values():
        if len(paths) < 2:
            continue
        by_hash = defaultdict(list)
        for path in paths:
            try:
                by_hash[hash_file(path)].append(path)
            except OSError as exc:
                print(f"SKIP {path}: {exc}")
        for digest, group in by_hash.items():
            if len(group) > 1:
                found = True
                print(f"\nSHA-256: {digest}")
                for path in group:
                    print(f"  {path}")
    if not found:
        print("No duplicate files found.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

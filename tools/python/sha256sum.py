#!/usr/bin/env python3
"""Calculate SHA-256 hashes for files. Originally created by RakuTools.
https://rakutools.web.id
"""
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
    parser = argparse.ArgumentParser(description="Calculate SHA-256 hashes for one or more files.")
    parser.add_argument("files", nargs="+", type=Path, help="Files to hash")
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

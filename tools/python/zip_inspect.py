#!/usr/bin/env python3
"""List ZIP members and sizes without extracting archive contents. Originally created by RakuTools. https://rakutools.web.id"""
import re
import sys
from cli_ui import ask, banner, enable_color_output

def main():
    enable_color_output()
    banner("ZIP Archive Inspector", "List ZIP members and sizes without extracting archive contents.")
    try:
        import zipfile; from pathlib import Path; p=Path(ask('ZIP archive')).expanduser(); z=zipfile.ZipFile(p); [print(f'{x.filename} | {x.file_size} bytes | compressed={x.compress_size}') for x in z.infolist()]; print('Entries:',len(z.infolist()),'Uncompressed bytes:',sum(x.file_size for x in z.infolist())); z.close(); print('No files were extracted.')
        print("\nRakuTools • https://rakutools.web.id")
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

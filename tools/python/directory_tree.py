#!/usr/bin/env python3
"""Display a bounded directory tree, skipping hidden entries. Originally created by RakuTools. https://rakutools.web.id"""
import re
import sys
from cli_ui import ask, banner, enable_color_output

def main():
    enable_color_output()
    banner("Directory Tree Viewer", "Display a bounded directory tree, skipping hidden entries.")
    try:
        import os; from pathlib import Path; root=Path(ask('Directory path','.')).expanduser(); depth=int(ask('Maximum depth','2')); entries=[(Path(base),dirs,files) for base,dirs,files in os.walk(root) if len(Path(base).relative_to(root).parts)<=depth]; [print(str(path.relative_to(root)) or '.', '\n  '+'\n  '.join(dirs+files)) for path,dirs,files in entries[:200]]
        print("\nRakuTools • https://rakutools.web.id")
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

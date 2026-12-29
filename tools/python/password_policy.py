#!/usr/bin/env python3
"""Check password length and character class requirements
RakuTools — https://rakutools.web.id
"""
import sys
from cli_ui import banner, enable_color_output, ask
from extra_engine import run_tool
def main():
    enable_color_output()
    banner("Password Policy Checker", "Check password length and character class requirements")
    try: return run_tool("password_policy", ask("Input", secret=true))
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
if __name__ == "__main__": raise SystemExit(main())

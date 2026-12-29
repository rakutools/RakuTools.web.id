#!/usr/bin/env python3
"""Generate cryptographically secure passwords. Originally created by RakuTools.
https://rakutools.web.id
"""

import sys
from cli_ui import ask, ask_yes_no, banner, enable_color_output
import argparse
import secrets
import string

def main() -> int:
    enable_color_output()
    banner("Secure Password Generator", "Generate cryptographically secure random passwords.")
    parser = argparse.ArgumentParser(description="Generate a random password using Python's secrets module.")
    parser.add_argument("-l", "--length", type=int, default=20, help="Password length (default: 20; range: 8-256)")
    parser.add_argument("--no-symbols", action="store_true", help="Exclude punctuation characters")
    if len(sys.argv) == 1:
            if len(sys.argv) == 1:
                length = ask("Password length (8-256)", "20")
                sys.argv.extend(["--length", length])
                if not ask_yes_no("Include symbols?", True):
                    sys.argv.append("--no-symbols")

    args = parser.parse_args()

    if not 8 <= args.length <= 256:
        parser.error("length must be between 8 and 256")

    alphabet = string.ascii_letters + string.digits
    if not args.no_symbols:
        alphabet += "!@#$%^&*()-_=+[]{}:,.?"
    # Ensure at least one character from each selected character class.
    groups = [string.ascii_lowercase, string.ascii_uppercase, string.digits]
    if not args.no_symbols:
        groups.append("!@#$%^&*()-_=+[]{}:,.?")
    chars = [secrets.choice(group) for group in groups]
    chars.extend(secrets.choice(alphabet) for _ in range(args.length - len(chars)))
    secrets.SystemRandom().shuffle(chars)
    print("".join(chars))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

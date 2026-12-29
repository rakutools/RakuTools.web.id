#!/usr/bin/env python3
"""Shared interactive terminal UI for RakuTools CLI scripts.
RakuTools — https://rakutools.web.id
"""
import builtins
import getpass
import os
import sys

_ENABLED = False
_ORIGINAL_PRINT = builtins.print

class C:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    CYAN = "\033[36m"
    BLUE = "\033[34m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    RED = "\033[31m"
    DIM = "\033[2m"

def color_enabled():
    return sys.stdout.isatty() and "NO_COLOR" not in os.environ and os.environ.get("TERM") != "dumb"

def paint(value, color):
    if not color_enabled():
        return str(value)
    return color + str(value) + C.RESET

def enable_color_output():
    """Colorize standard print output without changing the tool's data processing."""
    global _ENABLED
    if _ENABLED:
        return
    def colored_print(*values, **kwargs):
        sep = kwargs.get("sep", " ")
        message = sep.join(str(v) for v in values)
        upper = message.lstrip().upper()
        if upper.startswith(("ERROR", "INVALID", "FAILED", "CLOSED", "UNREACHABLE")):
            shade = C.RED
        elif upper.startswith(("WARNING", "TIMEOUT", "SKIP")):
            shade = C.YELLOW
        elif upper.startswith(("OPEN:", "SUCCESS", "VALID", "FOUND", "SHA-256")):
            shade = C.GREEN
        else:
            shade = C.CYAN
        if color_enabled() and message:
            values = (shade + message + C.RESET,)
            kwargs.pop("sep", None)
        _ORIGINAL_PRINT(*values, **kwargs)
    builtins.print = colored_print
    _ENABLED = True

def banner(name, description):
    line = "═" * 62
    _ORIGINAL_PRINT(paint(line, C.BLUE))
    _ORIGINAL_PRINT(paint("  RAKUTOOLS  /  FREE CLI UTILITIES", C.BOLD + C.CYAN))
    _ORIGINAL_PRINT(paint("  " + name, C.BOLD + C.GREEN))
    _ORIGINAL_PRINT(paint("  " + description, C.DIM))
    _ORIGINAL_PRINT(paint("  https://rakutools.web.id", C.BLUE))
    _ORIGINAL_PRINT(paint(line, C.BLUE))

def ask(label, default=None, secret=False):
    suffix = f" [{default}]" if default is not None else ""
    prompt_text = paint(f"? {label}{suffix}: ", C.BOLD + C.CYAN)
    value = getpass.getpass(prompt_text) if secret else input(prompt_text)
    value = value.strip()
    return value if value else (str(default) if default is not None else "")

def ask_yes_no(label, default=True):
    marker = "Y/n" if default else "y/N"
    while True:
        value = ask(f"{label} ({marker})", "y" if default else "n").lower()
        if value in ("y", "yes"):
            return True
        if value in ("n", "no"):
            return False
        _ORIGINAL_PRINT(paint("Enter y or n.", C.YELLOW))

def finish():
    _ORIGINAL_PRINT(paint("\nRakuTools • https://rakutools.web.id", C.DIM))

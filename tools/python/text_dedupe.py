#!/usr/bin/env python3
"""Remove duplicate non-empty lines while preserving order.
RakuTools — https://rakutools.web.id
"""
from cli_ui import banner, enable_color_output, ask
def main():
    enable_color_output()
    banner("Text Deduplicator", "Remove duplicate non-empty lines while preserving order.")
    text=ask('Paste lines')
    print('\\n'.join(dict.fromkeys(x for x in text.splitlines() if x.strip())))
if __name__ == "__main__": main()

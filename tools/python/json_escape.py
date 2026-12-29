#!/usr/bin/env python3
"""Escape text as a valid JSON string literal.
RakuTools — https://rakutools.web.id
"""
from cli_ui import banner, enable_color_output, ask
def main():
    enable_color_output()
    banner("JSON String Escaper", "Escape text as a valid JSON string literal.")
    import json
    print(json.dumps(ask('Text'),ensure_ascii=False))
if __name__ == "__main__": main()

#!/usr/bin/env python3
"""Validate each non-empty line as an independent JSON value.
RakuTools — https://rakutools.web.id
"""
from cli_ui import banner, enable_color_output, ask
def main():
    enable_color_output()
    banner("JSONL Validator", "Validate each non-empty line as an independent JSON value.")
    import json
    text=ask('JSONL input')
    errors=[]
    for i,line in enumerate(text.splitlines(),1):
        if line.strip():
            try: json.loads(line)
            except json.JSONDecodeError as e: errors.append(f'Line {i}: {e.msg}')
    print('Valid JSONL' if not errors else '\\n'.join(errors))
if __name__ == "__main__": main()

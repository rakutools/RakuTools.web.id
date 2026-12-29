#!/usr/bin/env python3
"""Calculate SHA-1 for legacy compatibility checks only.
RakuTools — https://rakutools.web.id
"""
from cli_ui import banner, enable_color_output, ask
def main():
    enable_color_output()
    banner("SHA-1 Legacy Digest", "Calculate SHA-1 for legacy compatibility checks only.")
    import hashlib
    text=ask('Text')
    print(hashlib.sha1(text.encode()).hexdigest())
if __name__ == "__main__": main()

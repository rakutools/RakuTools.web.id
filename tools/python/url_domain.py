#!/usr/bin/env python3
"""Extract hostnames from pasted HTTP or HTTPS URLs.
RakuTools — https://rakutools.web.id
"""
from cli_ui import banner, enable_color_output, ask
def main():
    enable_color_output()
    banner("URL Host Extractor", "Extract hostnames from pasted HTTP or HTTPS URLs.")
    from urllib.parse import urlsplit
    text=ask('URL')
    u=urlsplit(text if '://' in text else 'https://'+text)
    print('Host:',u.hostname or 'Not detected')
if __name__ == "__main__": main()

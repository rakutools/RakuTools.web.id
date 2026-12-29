#!/usr/bin/env python3
"""Remove markup tags from a text fragment; not an HTML sanitizer.
RakuTools — https://rakutools.web.id
"""
from cli_ui import banner, enable_color_output, ask
def main():
    enable_color_output()
    banner("HTML Tag Stripper", "Remove markup tags from a text fragment; not an HTML sanitizer.")
    import re,html
    text=ask('HTML fragment')
    print(html.unescape(re.sub(r'<[^>]*>',' ',text)))
if __name__ == "__main__": main()

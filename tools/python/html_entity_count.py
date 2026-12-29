#!/usr/bin/env python3
"""Count named and numeric HTML entities in text.
RakuTools — https://rakutools.web.id
"""
from cli_ui import banner, enable_color_output, ask
def main():
    enable_color_output()
    banner("HTML Entity Counter", "Count named and numeric HTML entities in text.")
    import re
    text=ask('Text')
    print('Entities found:',len(re.findall(r'&(?:[A-Za-z]+|#\\d+|#x[0-9A-Fa-f]+);',text)))
if __name__ == "__main__": main()

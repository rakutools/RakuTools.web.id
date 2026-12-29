#!/usr/bin/env python3
"""Interactive launcher for the RakuTools Python CLI collection.
RakuTools — https://rakutools.web.id
"""
import subprocess
import sys
from pathlib import Path
from cli_ui import C, paint, banner, ask, enable_color_output

TOOLS = [
    ("1", "SHA-256 File Checker", "sha256sum.py"),
    ("2", "JSON Formatter", "jsonfmt.py"),
    ("3", "Secure Password Generator", "password_gen.py"),
    ("4", "URL Parser", "urlparse_cli.py"),
    ("5", "TCP Connectivity Checker", "tcp_check.py"),
    ("6", "Base64 Encoder / Decoder", "base64_tool.py"),
    ("7", "URL Component Codec", "url_codec.py"),
    ("8", "Text Statistics", "text_stats.py"),
    ("9", "CSV to JSON Converter", "csv_to_json.py"),
    ("10", "Regular Expression Tester", "regex_test.py"),
    ("11", "DNS Lookup", "dns_lookup.py"),
    ("12", "TLS Certificate Inspector", "tls_inspect.py"),
    ("13", "HTTP Response Headers", "http_headers.py"),
    ("14", "JWT Decoder", "jwt_decode.py"),
    ("15", "Duplicate File Finder", "duplicate_files.py"),
    ("16", "UUID Generator", "uuid_gen.py"),
    ("17", "Unix Timestamp Converter", "timestamp_tool.py"),
    ("18", "IP Subnet Calculator", "ip_subnet.py"),
    ("19", "IP Address Validator", "ipv4_validator.py"),
    ("20", "Port List Normalizer", "port_list_parser.py"),
    ("21", "File Size Analyzer", "file_size.py"),
    ("22", "Directory Tree Viewer", "directory_tree.py"),
    ("23", "Text Diff Viewer", "text_diff.py"),
    ("24", "URL Query Inspector", "query_inspector.py"),
    ("25", "HTML Entity Codec", "html_entities.py"),
    ("26", "JSON Lines Validator", "jsonl_check.py"),
    ("27", "CSV Profiler", "csv_profile.py"),
    ("28", "Log Pattern Analyzer", "log_analyzer.py"),
    ("29", "Environment Variable Auditor", "env_audit.py"),
    ("30", "ZIP Archive Inspector", "zip_inspect.py"),
    ("31", "HMAC-SHA256 Calculator", "hmac_tool.py"),
    ("32", "Secure Token Generator", "random_token.py"),
    ("33", "Text Hash Calculator", "text_hash.py"),
    ("34", "Markdown Link Extractor", "markdown_links.py"),
    ("35", "Cron Expression Helper", "cron_helper.py"),
    ("36", "Hex Encoder", "hex_encode.py"),
    ("37", "Hex Decoder", "hex_decode.py"),
    ("38", "Binary Encoder", "binary_encode.py"),
    ("39", "Binary Decoder", "binary_decode.py"),
    ("40", "ROT13 Converter", "rot13.py"),
    ("41", "Caesar Cipher", "caesar.py"),
    ("42", "Slug Generator", "slugify.py"),
    ("43", "Uppercase Converter", "text_upper.py"),
    ("44", "Lowercase Converter", "text_lower.py"),
    ("45", "Title Case Converter", "text_title.py"),
    ("46", "Text Reverser", "text_reverse.py"),
    ("47", "Text Metrics", "text_metrics.py"),
    ("48", "Word Frequency Counter", "word_frequency.py"),
    ("49", "Character Frequency Counter", "char_frequency.py"),
    ("50", "Duplicate Line Remover", "line_dedupe.py"),
    ("51", "Line Sorter", "line_sort.py"),
    ("52", "Line Numbering", "line_number.py"),
    ("53", "Whitespace Trimmer", "trim_lines.py"),
    ("54", "Blank Line Remover", "blank_remove.py"),
    ("55", "Base64 Encoder", "base64_encode.py"),
    ("56", "Base64 Decoder", "base64_decode.py"),
    ("57", "URL Component Encoder", "url_encode.py"),
    ("58", "URL Component Decoder", "url_decode.py"),
    ("59", "HTML Entity Encoder", "html_encode.py"),
    ("60", "HTML Entity Decoder", "html_decode.py"),
    ("61", "JSON Pretty Printer", "json_pretty.py"),
    ("62", "JSON Minifier", "json_minify.py"),
    ("63", "JSON Validator", "json_validate.py"),
    ("64", "JSON Key Sorter", "json_sort.py"),
    ("65", "JWT Payload Decoder", "jwt_decode.py"),
    ("66", "Regex Syntax Checker", "regex_check.py"),
    ("67", "Email Extractor", "email_extract.py"),
    ("68", "URL Extractor", "url_extract.py"),
    ("69", "IP Address Validator", "ip_validate.py"),
    ("70", "CIDR Inspector", "cidr_info.py"),
    ("71", "DNS Resolver", "dns_resolve.py"),
    ("72", "Reverse DNS Resolver", "reverse_dns.py"),
    ("73", "URL Inspector", "url_inspect.py"),
    ("74", "HTTP Status Explainer", "http_status.py"),
    ("75", "HEX Color Converter", "hex_color.py"),
    ("76", "ISO Date Inspector", "iso_date.py"),
    ("77", "Unix Timestamp Converter", "timestamp_date.py"),
    ("78", "Text Entropy Estimator", "text_entropy.py"),
    ("79", "Unicode Inspector", "unicode_info.py"),
    ("80", "ASCII Code Viewer", "ascii_codes.py"),
    ("81", "Number Base Converter", "number_base.py"),
    ("82", "Secure Token Generator", "secure_token.py"),
    ("83", "Secure Random Integer", "random_int.py"),
    ("84", "Password Strength Estimator", "password_score.py"),
    ("85", "HMAC-SHA256 Calculator", "hmac_sha256.py"),
    ("86", "SHA-256 Text Hash", "sha256_text.py"),
    ("87", "SHA-512 Text Hash", "sha512_text.py"),
    ("88", "SHA3-256 Text Hash", "sha3_text.py"),
    ("89", "MD5 Text Digest", "md5_text.py"),
    ("90", "URL Query Parser", "url_query.py"),
    ("91", "Query String Builder", "query_build.py"),
    ("92", "MIME Type Guesser", "mime_guess.py"),
    ("93", "HTTP Date Parser", "http_date.py"),
    ("94", "CSV Text Inspector", "csv_inspect.py"),
    ("95", "XML Validator", "xml_validate.py"),
    ("96", "INI Parser", "ini_inspect.py"),
    ("97", "Password Policy Checker", "password_policy.py"),
    ("98", "CSP Template Builder", "csp_template.py"),
    ("99", "Security Header Template", "security_headers.py"),
    ("100", "HTML Entity Counter", "html_entity_count.py"),
]

def main() -> int:
    enable_color_output()
    root = Path(__file__).resolve().parent
    while True:
        banner("FREE PYTHON CLI COLLECTION", "Choose a utility to launch")
        for number, title, filename in TOOLS:
            print(f"  {paint(number.rjust(2), C.GREEN)}  {title}")
        print(f"  {paint('q', C.YELLOW)}   Exit")
        choice = ask("Select a tool")
        if choice.lower() in ("q", "quit", "exit"):
            print(paint("RakuTools session closed.", C.DIM))
            return 0
        selected = next((item for item in TOOLS if item[0] == choice), None)
        if selected is None:
            print(paint("Invalid selection. Choose a listed number.", C.RED))
            continue
        script = root / selected[2]
        print(paint(f"\nLaunching {selected[1]}...\n", C.BLUE))
        result = subprocess.run([sys.executable, str(script)])
        print(paint(f"\nExit code: {result.returncode}", C.DIM))
        if ask("Return to the tool menu? (y/n)", "y").lower() not in ("y", "yes"):
            return result.returncode

if __name__ == "__main__":
    raise SystemExit(main())

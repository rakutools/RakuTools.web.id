# RakuTools Python CLI Scripts

Small command-line utilities that use the Python 3 standard library. No third-party packages are required.

Every script includes RakuTools attribution. See the repository [LICENSE](../../LICENSE) for usage and redistribution terms.

## Requirements

- Python 3.8 or newer
- A terminal (Linux, macOS, or Windows)

Run scripts with `python3` (or `python` on Windows):

| Script | Purpose | Example |
| --- | --- | --- |
| `sha256sum.py` | Calculate SHA-256 hashes of files | `python3 sha256sum.py file.zip` |
| `jsonfmt.py` | Validate and format JSON | `python3 jsonfmt.py data.json` |
| `password_gen.py` | Generate a secure random password | `python3 password_gen.py --length 24` |
| `urlparse_cli.py` | Inspect URL components without connecting | `python3 urlparse_cli.py https://example.com/path?a=1` |
| `tcp_check.py` | Test one TCP host and port | `python3 tcp_check.py example.com 443` |

## Additional utilities (10 more scripts)


| `base64_tool.py` | Encode/decode Base64 | `python3 base64_tool.py --encode "hello"` |
| `url_codec.py` | Percent-encode/decode URL components | `python3 url_codec.py --encode "hello world"` |
| `text_stats.py` | Count words, lines, characters, and bytes | `python3 text_stats.py notes.txt` |
| `csv_to_json.py` | Convert CSV to JSON | `python3 csv_to_json.py data.csv -o data.json` |
| `regex_test.py` | Test a Python regular expression | `python3 regex_test.py "\\d+" "abc123"` |
| `dns_lookup.py` | Resolve host addresses via system DNS | `python3 dns_lookup.py example.com` |
| `tls_inspect.py` | Inspect a TLS certificate | `python3 tls_inspect.py example.com` |
| `http_headers.py` | Fetch HTTP response headers with HEAD | `python3 http_headers.py https://example.com` |
| `jwt_decode.py` | Decode JWT header and payload locally | `python3 jwt_decode.py "$TOKEN"` |
| `duplicate_files.py` | Find duplicate files by SHA-256 | `python3 duplicate_files.py ./downloads` |


## Examples

### SHA-256
```bash
python3 sha256sum.py archive.zip document.pdf
```

### JSON formatting and validation
```bash
python3 jsonfmt.py response.json
python3 jsonfmt.py response.json --minify
cat response.json | python3 jsonfmt.py --sort-keys
```

### Password generation
```bash
python3 password_gen.py --length 32
python3 password_gen.py --length 20 --no-symbols
```

### URL inspection
```bash
python3 urlparse_cli.py 'https://example.com:8443/api/items?limit=10'
```

This parses the URL locally and does not send a request.

### TCP connectivity check
```bash
python3 tcp_check.py example.com 443 --timeout 5
```

This makes a single TCP connection attempt. Only test hosts and services you own or are explicitly authorized to assess. A timeout or failed connection does not prove that a service is offline; firewalls and network filtering can affect the result.

## Notes

- These are standalone scripts, not an installed package.
- Do not pass passwords, API keys, or other secrets as command-line arguments if your environment records shell history or process arguments.
- Review each script before running it in a production environment.

---
**RakuTools** · [https://rakutools.web.id](https://rakutools.web.id)


## Additional usage examples

```bash
# Base64
python3 base64_tool.py --encode "RakuTools"
python3 base64_tool.py --decode "UmFrdVRvb2xz"

# URL component encoding
python3 url_codec.py --encode "hello world & tools"

# Text statistics
python3 text_stats.py README.md

# CSV to JSON
python3 csv_to_json.py users.csv --output users.json

# Regex test
python3 regex_test.py "\\badmin\\b" "admin user"

# DNS resolution
python3 dns_lookup.py example.com

# TLS certificate inspection
python3 tls_inspect.py example.com --port 443

# HTTP response headers
python3 http_headers.py https://example.com

# Decode a JWT (signature is not verified)
python3 jwt_decode.py "$TOKEN"

# Find duplicate files (read-only)
python3 duplicate_files.py ./downloads
```

Network utilities send requests or open connections to the specified host. Use them only on systems you own or are authorized to test. JWT decoding is for inspection only and does not validate signatures or claims.

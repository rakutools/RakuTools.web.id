# RakuTools Python CLI Collection

**Free interactive terminal utilities by [RakuTools](https://rakutools.web.id/).**

Every utility has a branded RakuTools banner, colored terminal feedback on supported terminals, interactive prompts when run without arguments, and direct command-line usage for automation.

## Quick start

```bash
git clone https://github.com/rakutools/RakuTools.web.id.git
cd RakuTools.web.id/tools/python
python3 menu.py
```

The interactive launcher lets you select any of the 100 utilities. To run an individual utility, use `python3 script_name.py`.

## Requirements

- Python 3.8 or newer.
- No third-party Python packages required.
- A terminal that supports ANSI colors for colored output.

## Tool catalog and explanations

| Script | What it does | Example |
| --- | --- | --- |
| `sha256sum.py` | Calculates SHA-256 hashes of files. Useful for integrity checks and comparing downloaded artifacts. | `python3 sha256sum.py archive.zip` |
| `jsonfmt.py` | Parses JSON to validate syntax, pretty-print, minify, or sort keys. | `python3 jsonfmt.py data.json` |
| `password_gen.py` | Generates passwords with Python's cryptographically secure `secrets` module. | `python3 password_gen.py --length 32` |
| `urlparse_cli.py` | Splits an HTTP(S) URL into scheme, hostname, port, path, query, and fragment. It does not connect to the URL. | `python3 urlparse_cli.py https://example.com/api` |
| `tcp_check.py` | Attempts one TCP connection to a host and port to check basic reachability. | `python3 tcp_check.py example.com 443` |
| `base64_tool.py` | Encodes UTF-8 text to Base64 or decodes Base64 text. Base64 is encoding, not encryption. | `python3 base64_tool.py --encode "RakuTools"` |
| `url_codec.py` | Percent-encodes or decodes a URL component. | `python3 url_codec.py --encode "hello world"` |
| `text_stats.py` | Reports character, word, line, and UTF-8 byte counts for a text file. | `python3 text_stats.py notes.txt` |
| `csv_to_json.py` | Converts a CSV file with a header row into a JSON array of objects. | `python3 csv_to_json.py data.csv -o data.json` |
| `regex_test.py` | Finds matches for a Python regular expression and reports match offsets. | `python3 regex_test.py "\\d+" "abc123"` |
| `dns_lookup.py` | Resolves host addresses using the system DNS resolver. | `python3 dns_lookup.py example.com` |
| `tls_inspect.py` | Opens a TLS connection and displays certificate and negotiated TLS details. | `python3 tls_inspect.py example.com` |
| `http_headers.py` | Sends one HTTP HEAD request and displays the response status and headers. | `python3 http_headers.py https://example.com` |
| `jwt_decode.py` | Decodes JWT header and payload JSON locally for inspection. It does not validate the signature or claims. | `python3 jwt_decode.py "$TOKEN"` |
| `duplicate_files.py` | Finds duplicate files by size and SHA-256. It never deletes or modifies files. | `python3 duplicate_files.py ./downloads` |
| `uuid_gen.py` | Generate UUIDv4 identifiers using secure randomness. | `python3 uuid_gen.py` |
| `timestamp_tool.py` | Convert Unix timestamps and ISO-8601 dates. | `python3 timestamp_tool.py` |
| `ip_subnet.py` | Inspect IPv4/IPv6 CIDR network details. | `python3 ip_subnet.py` |
| `ipv4_validator.py` | Validate an IP literal and display address classifications. | `python3 ipv4_validator.py` |
| `port_list_parser.py` | Normalize port lists and ranges; performs no network scan. | `python3 port_list_parser.py` |
| `file_size.py` | Show file size in bytes and human-readable units. | `python3 file_size.py` |
| `directory_tree.py` | Display a bounded directory tree, skipping hidden entries. | `python3 directory_tree.py` |
| `text_diff.py` | Compare two UTF-8 text files using a unified diff. | `python3 text_diff.py` |
| `query_inspector.py` | Parse and display decoded URL query parameters without making requests. | `python3 query_inspector.py` |
| `html_entities.py` | Encode or decode HTML entities. | `python3 html_entities.py` |
| `jsonl_check.py` | Validate JSONL records and report malformed line numbers. | `python3 jsonl_check.py` |
| `csv_profile.py` | Summarize CSV row counts, empty cells, and distinct values per column. | `python3 csv_profile.py` |
| `log_analyzer.py` | Count common severity labels in a local text log. | `python3 log_analyzer.py` |
| `env_audit.py` | List environment variable names and mask likely sensitive values. | `python3 env_audit.py` |
| `zip_inspect.py` | List ZIP members and sizes without extracting archive contents. | `python3 zip_inspect.py` |
| `hmac_tool.py` | Calculate an HMAC-SHA256 digest for a message and secret key. | `python3 hmac_tool.py` |
| `random_token.py` | Generate URL-safe random tokens using Python secrets. | `python3 random_token.py` |
| `text_hash.py` | Calculate SHA-256, SHA-512, and BLAKE2b text digests. | `python3 text_hash.py` |
| `markdown_links.py` | Extract Markdown link destinations from a local file; does not fetch URLs. | `python3 markdown_links.py` |
| `cron_helper.py` | Check basic five-field numeric cron syntax; does not schedule jobs. | `python3 cron_helper.py` |

## Interactive mode

Run a script without arguments to start its prompts:

```bash
python3 password_gen.py
python3 base64_tool.py
python3 dns_lookup.py
python3 tls_inspect.py
```

The tool displays its RakuTools banner and asks for the required input. JWT input is requested with terminal echo disabled where supported.

## Command-line examples

```bash
# File integrity
python3 sha256sum.py archive.zip document.pdf

# JSON validation and formatting
python3 jsonfmt.py response.json
python3 jsonfmt.py response.json --minify --sort-keys

# Password generation
python3 password_gen.py --length 32
python3 password_gen.py --length 20 --no-symbols

# URL parsing and encoding
python3 urlparse_cli.py 'https://example.com:8443/api?limit=10'
python3 url_codec.py --encode 'hello world & tools'

# Base64
python3 base64_tool.py --encode 'RakuTools'
python3 base64_tool.py --decode 'UmFrdVRvb2xz'

# Text and data conversion
python3 text_stats.py README.md
python3 csv_to_json.py input.csv --output output.json

# Regex
python3 regex_test.py '\\badmin\\b' 'admin user'

# Authorized network diagnostics
python3 dns_lookup.py example.com
python3 tcp_check.py example.com 443 --timeout 5
python3 tls_inspect.py example.com --port 443
python3 http_headers.py https://example.com

# Local JWT inspection and duplicate search
python3 jwt_decode.py "$TOKEN"
python3 duplicate_files.py ./downloads
```

## Color and terminal behavior

- Cyan: general output and prompts.
- Green: successful results and positive states.
- Yellow: warnings, timeouts, and skipped items.
- Red: errors and invalid input.
- Blue: RakuTools branding and section separators.

Colors are automatically disabled when output is not a TTY, when `NO_COLOR` is set, or when `TERM=dumb`. The tools remain usable in terminals without color support.

## Security and privacy notes

1. **Network scope:** DNS, TCP, TLS, and HTTP tools send queries or connections to the supplied host. Only test assets you own or are explicitly authorized to assess.
2. **HTTP behavior:** the header checker sends a single HEAD request; some servers do not implement HEAD or return different behavior from GET.
3. **TLS verification:** the TLS inspector uses the platform's default certificate verification. A failed handshake may be caused by trust, hostname, or network configuration.
4. **JWT:** decoding is not verification. Treat all decoded claims as untrusted until the signature and claims are independently validated.
5. **Password output:** generated passwords are printed to the terminal. Avoid terminal recording, shared sessions, or copying secrets into shell history.
6. **File handling:** hash and duplicate tools read file contents. The duplicate finder is read-only; CSV conversion writes only to the output path you specify.

## RakuTools attribution and license

Each script includes RakuTools branding and the official website:

```text
Originally created by RakuTools — https://rakutools.web.id
```

See the repository [LICENSE](../../LICENSE). Retain the copyright, license, and attribution notice when redistributing copies or substantial portions of the scripts.

---

**RakuTools** · [https://rakutools.web.id](https://rakutools.web.id)


## Additional tools (36–100)

The launcher includes 100 numbered entries. The expanded scripts cover:

| Area | Utilities |
| --- | --- |
| Text | Hex and binary codecs, ROT13, Caesar, slug generation, case conversion, reversal, metrics, frequency analysis, line sorting, numbering, deduplication, and whitespace cleanup |
| Encoding and data | Base64, URL component encoding, HTML entities, JSON formatting/validation/key sorting, JWT payload decoding, CSV inspection, XML validation, and INI parsing |
| Network | IP validation, CIDR inspection, DNS resolution, reverse DNS, URL parsing, HTTP status explanations, and query-string parsing/building |
| Cryptography | Secure tokens, UUIDs, secure random integers, HMAC-SHA256, SHA-256, SHA-512, SHA3-256, MD5, and entropy estimation |
| Developer and security | Regex syntax checks, MIME guessing, password policy/strength heuristics, CSP templates, and HTTP security-header templates |

Most scripts run as `python3 script_name.py` and prompt for input. The shared `extra_engine.py` contains reusable operations; `cli_ui.py` provides interactive prompts, the branded banner, and ANSI color handling.

**Limitations:** JWT decoding is not signature verification. Password checks are heuristics and do not query breached-password databases. MD5 and SHA-1 are included only for legacy compatibility. Generated CSP and security-header templates require review before production deployment.

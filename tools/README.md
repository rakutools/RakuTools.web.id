# RakuTools Free Scripts

<p align="center">
  <strong>Free command-line utilities for developers and security-minded users.</strong><br>
  Interactive terminal tools, practical scripts, and readable source code.
</p>

<p align="center">
  <a href="https://rakutools.web.id/"><img src="https://img.shields.io/badge/Website-RakuTools.web.id-2563eb?style=for-the-badge" alt="RakuTools website"></a>
  <a href="https://github.com/rakutools/RakuTools.web.id/tree/main/tools/python"><img src="https://img.shields.io/badge/Python-CLI%20Collection-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python CLI collection"></a>
</p>

**RakuTools Free Scripts** is a collection of free terminal utilities published by [RakuTools](https://rakutools.web.id/). The scripts are designed for interactive use, provide colored terminal feedback when the terminal supports ANSI colors, and can also be used with command-line arguments.

> This README is the main index and usage guide for the `tools/` directory. Treat it as the entry point ("the key") to the script collection. Detailed instructions and examples are maintained in each language directory.

## Quick start

```bash
git clone https://github.com/rakutools/RakuTools.web.id.git
cd RakuTools.web.id/tools/python
python3 menu.py

# PHP collection (open a second terminal or return to the repository root)
cd ../php
php menu.php
```

The Python launcher opens an interactive menu containing 100 utilities. The PHP collection has its own 10-tool launcher. Both collections use interactive prompts and colored terminal output where supported.

## Available collections

| Directory | Description | Guide |
| --- | --- | --- |
| `python/` | 100 interactive Python terminal utilities | [Python CLI guide](python/README.md) |
| `php/` | 10 interactive PHP terminal utilities | [PHP CLI guide](php/README.md) |
| `javascript/` | 10 Node.js CLI utilities | [JavaScript guide](javascript/README.md) |
| `typescript/` | 10 TypeScript CLI utilities | [TypeScript guide](typescript/README.md) |
| `go/` | 10 Go CLI utilities | [Go guide](go/README.md) |
| `rust/` | 10 Rust CLI utilities | [Rust guide](rust/README.md) |
| `ruby/` | 10 Ruby CLI utilities | [Ruby guide](ruby/README.md) |

## Python CLI tools

| Tool | Description |
| --- | --- |
| SHA-256 File Checker | Calculate SHA-256 fingerprints for files to support integrity verification. |
| JSON Formatter | Validate JSON and pretty-print, minify, or sort object keys. |
| Secure Password Generator | Generate random passwords using Python's cryptographically secure `secrets` module. |
| URL Parser | Inspect scheme, hostname, port, path, query, and fragment without making a request. |
| TCP Connectivity Checker | Attempt one TCP connection to a specified host and port. |
| Base64 Encoder / Decoder | Encode UTF-8 text or decode Base64 text. |
| URL Component Codec | Percent-encode or decode URL components. |
| Text Statistics | Count characters, words, lines, and UTF-8 bytes. |
| CSV to JSON Converter | Convert CSV rows into a JSON array of objects. |
| Regular Expression Tester | Test a Python regular expression against supplied text. |
| DNS Lookup | Resolve host addresses using the operating system resolver. |
| TLS Certificate Inspector | Inspect a TLS certificate, protocol, cipher, issuer, and expiry. |
| HTTP Response Headers | Send one HEAD request and display response headers. |
| JWT Decoder | Decode JWT header and payload locally; does not verify the signature. |
| Duplicate File Finder | Identify duplicate files by SHA-256 without changing or deleting files. |
| UUID Generator | Generate UUIDv4 identifiers using secure randomness. |
| Unix Timestamp Converter | Convert Unix timestamps and ISO-8601 dates. |
| IP Subnet Calculator | Inspect IPv4/IPv6 CIDR network details. |
| IP Address Validator | Validate an IP literal and display address classifications. |
| Port List Normalizer | Normalize port lists and ranges; performs no network scan. |
| File Size Analyzer | Show file size in bytes and human-readable units. |
| Directory Tree Viewer | Display a bounded directory tree, skipping hidden entries. |
| Text Diff Viewer | Compare two UTF-8 text files using a unified diff. |
| URL Query Inspector | Parse and display decoded URL query parameters without making requests. |
| HTML Entity Codec | Encode or decode HTML entities. |
| JSON Lines Validator | Validate JSONL records and report malformed line numbers. |
| CSV Profiler | Summarize CSV row counts, empty cells, and distinct values per column. |
| Log Pattern Analyzer | Count common severity labels in a local text log. |
| Environment Variable Auditor | List environment variable names and mask likely sensitive values. |
| ZIP Archive Inspector | List ZIP members and sizes without extracting archive contents. |
| HMAC-SHA256 Calculator | Calculate an HMAC-SHA256 digest for a message and secret key. |
| Secure Token Generator | Generate URL-safe random tokens using Python secrets. |
| Text Hash Calculator | Calculate SHA-256, SHA-512, and BLAKE2b text digests. |
| Markdown Link Extractor | Extract Markdown link destinations from a local file; does not fetch URLs. |
| Cron Expression Helper | Check basic five-field numeric cron syntax; does not schedule jobs. |

## Interface standards

- **Interactive prompts:** tools request missing input when launched without command-line arguments.
- **Colored terminal UI:** branded banner, prompts, and categorized output colors are enabled on supported terminals.
- **No mandatory third-party packages:** Python tools use the standard library.
- **Direct CLI support:** command-line arguments and standard input workflows remain available where documented.
- **RakuTools attribution:** each script includes RakuTools identification and the official website.

Color can be disabled by setting the `NO_COLOR` environment variable. Non-interactive output is designed to remain readable when ANSI colors are unavailable.

## Requirements

- Python 3.8 or newer.
- Linux, macOS, or Windows terminal.
- Network access only for utilities that explicitly perform DNS resolution, TCP connections, TLS inspection, or HTTP requests.

## Responsible use

Network utilities interact with the host supplied by the operator. Only use them against systems you own or have explicit authorization to test. A timeout or failed connection is not proof that a service is offline.

The JWT decoder only decodes token sections. It does not verify cryptographic signatures, issuer, audience, expiration, or authorization claims. Never treat decoded data as trusted.

The duplicate finder is read-only and does not delete files. Review output before taking any manual cleanup action.

## License and attribution

Scripts are distributed under the repository [LICENSE](../LICENSE). Retain the copyright, license, and RakuTools attribution notices when copying or redistributing the scripts or substantial portions of them.

Required attribution:

```text
Originally created by RakuTools — https://rakutools.web.id
```

## Official links

- Website: [https://rakutools.web.id](https://rakutools.web.id)
- Free scripts: [GitHub tools directory](https://github.com/rakutools/RakuTools.web.id/tree/main/tools)
- Python CLI collection: [GitHub Python scripts](https://github.com/rakutools/RakuTools.web.id/tree/main/tools/python)
- Security disclosure: [https://rakutools.web.id/report](https://rakutools.web.id/report)

---

<p align="center">
  <strong>RakuTools</strong><br>
  <sub>Useful tools. One place. Ready when you are.</sub><br>
  <a href="https://rakutools.web.id/">rakutools.web.id</a>
</p>


## Expanded CLI collection (36–100)

The launcher now exposes 100 numbered utilities. The expanded collection covers text transformation, encoding, JSON/JWT inspection, IP and DNS utilities, date conversion, hashing, password checks, HTTP metadata, and security-header templates.

Start the collection with:

```bash
cd tools/python
python3 menu.py
```

Run an individual utility with `python3 script_name.py`. See the [Python guide](python/README.md) for details.

**Security notes:** JWT decoding does not verify signatures. Password strength checks are local heuristics, not breach checks. DNS utilities perform lookups only for the explicitly entered hostname or IP. MD5 and SHA-1 are for legacy compatibility, not security-sensitive integrity or authentication.

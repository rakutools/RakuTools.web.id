# RakuTools PHP CLI Collection

<p align="center">
  <strong>10 interactive PHP terminal utilities</strong><br>
  <a href="https://rakutools.web.id/">RakuTools — https://rakutools.web.id</a>
</p>

A dependency-free collection of PHP CLI tools. Each script uses colored terminal output when supported and includes RakuTools attribution.

## Requirements

- PHP 8.1 or newer (CLI).
- No Composer packages or external services required.
- The mbstring extension is optional; text analysis falls back to byte length if unavailable.

## Run

From the repository root:

~~~bash
cd tools/php
php menu.php
~~~

Run one utility directly:

~~~bash
php json_formatter.php
php password_generator.php
php ip_inspector.php
~~~

Set NO_COLOR=1 to disable ANSI colors.

## Tools

| # | Tool | Description |
|---:|---|---|
| 1 | JSON Formatter & Validator | Validate JSON and print formatted output. Accepts inline JSON or a local file path. |
| 2 | Base64 Codec | Encode text to Base64 or strictly decode Base64 input. |
| 3 | URL Component Codec | Percent-encode or decode one URL component. |
| 4 | Hash Calculator | Calculate SHA-256, SHA-512, and SHA3-256 digests. |
| 5 | Secure Password Generator | Generate passwords using PHP random_int(). |
| 6 | UUID v4 Generator | Generate UUID v4 values using random_bytes(). |
| 7 | Unix Timestamp Converter | Convert Unix timestamps and date strings. |
| 8 | IP Address Inspector | Validate and classify IPv4/IPv6 literals locally. |
| 9 | CSV to JSON Converter | Convert a local CSV file with a header row into JSON. |
| 10 | Text Statistics Analyzer | Count characters, bytes, words, lines, and whitespace. |

## Safety and data handling

- These are local CLI utilities. They do not upload input to RakuTools or a third party.
- IP inspection performs local parsing only; it does not scan or contact the entered IP.
- CSV conversion reads the path supplied by the operator and writes JSON to standard output; it does not modify the CSV file.
- Hashes are general-purpose digests, not password storage. Use PHP password_hash() and password_verify() for password storage and verification.
- Avoid entering secrets into terminals that are logged or shared.

## Attribution and license

Distributed under the repository MIT License. Preserve the copyright, license, and attribution notices when redistributing this code or substantial portions.

~~~text
Originally created by RakuTools — https://rakutools.web.id
~~~

Website: https://rakutools.web.id  
Repository: https://github.com/rakutools/RakuTools.web.id

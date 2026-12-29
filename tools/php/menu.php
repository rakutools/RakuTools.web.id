<?php
declare(strict_types=1);
require_once __DIR__ . '/cli.php';
$tools = [
    'json_formatter.php' => 'JSON Formatter / Validator',
    'base64_codec.php' => 'Base64 Encoder / Decoder',
    'url_codec.php' => 'URL Component Encoder / Decoder',
    'hash_calculator.php' => 'Hash Calculator (SHA-256 / SHA-512)',
    'password_generator.php' => 'Secure Password Generator',
    'uuid_generator.php' => 'UUID v4 Generator',
    'timestamp_converter.php' => 'Unix Timestamp Converter',
    'ip_inspector.php' => 'IP Address Inspector',
    'csv_to_json.php' => 'CSV to JSON Converter',
    'text_analyzer.php' => 'Text Statistics Analyzer',
];
while (true) {
    rt_banner('PHP Tools Menu');
    foreach (array_values($tools) as $i => $label) echo rt_color(sprintf(" %2d. ", $i + 1), RT_YELLOW) . $label . "\n";
    echo rt_color("  0. Exit", RT_RED) . "\n\n";
    $choice = rt_ask('Pilih tool');
    if ($choice === '0') { echo "RakuTools. Sampai jumpa.\n"; break; }
    $keys = array_keys($tools); $index = (int)$choice - 1;
    if (!isset($keys[$index])) { rt_error('Pilihan tidak valid.'); rt_pause(); continue; }
    $path = __DIR__ . '/' . $keys[$index];
    passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($path), $status);
    if ($status !== 0) rt_error("Tool selesai dengan exit code {$status}.");
    rt_pause();
}

<?php
declare(strict_types=1);
require_once __DIR__ . '/cli.php';
rt_banner('CSV to JSON Converter');
$path = rt_ask('Path file CSV');
if (!is_file($path) || !is_readable($path)) { rt_error('File tidak ditemukan atau tidak dapat dibaca.'); exit(1); }
$handle = fopen($path, 'rb');
if ($handle === false) { rt_error('Gagal membuka file.'); exit(1); }
$delimiter = rt_ask('Delimiter satu karakter', ',');
if (strlen($delimiter) !== 1) { fclose($handle); rt_error('Delimiter harus tepat satu karakter.'); exit(1); }
$headers = fgetcsv($handle, 0, $delimiter);
if ($headers === false) { fclose($handle); rt_error('CSV kosong.'); exit(1); }
$headers = array_map(static fn($v) => trim((string)$v), $headers);
$rows = [];
while (($row = fgetcsv($handle, 0, $delimiter)) !== false) {
    if (count($row) !== count($headers)) { rt_error('Baris dilewati karena jumlah kolom tidak sesuai.'); continue; }
    $rows[] = array_combine($headers, $row);
}
fclose($handle);
echo json_encode($rows, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_THROW_ON_ERROR) . "\n";
rt_ok(count($rows) . ' baris dikonversi.');

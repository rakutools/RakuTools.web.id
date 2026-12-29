<?php
declare(strict_types=1);
require_once __DIR__ . '/cli.php';
rt_banner('JSON Formatter & Validator');
$input = rt_ask('Masukkan JSON satu baris (atau path file JSON)');
if (is_file($input)) { $input = file_get_contents($input); if ($input === false) { rt_error('File tidak dapat dibaca.'); exit(1); } }
try {
    $data = json_decode($input, false, 512, JSON_THROW_ON_ERROR);
    echo json_encode($data, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE | JSON_THROW_ON_ERROR) . "\n";
    rt_ok('JSON valid.');
} catch (JsonException $e) { rt_error('JSON tidak valid: ' . $e->getMessage()); exit(1); }

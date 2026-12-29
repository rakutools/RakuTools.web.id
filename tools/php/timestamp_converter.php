<?php
declare(strict_types=1);
require_once __DIR__ . '/cli.php';
rt_banner('Unix Timestamp Converter');
$mode = strtolower(rt_ask('Mode (1=timestamp ke tanggal / 2=tanggal ke timestamp)', '1'));
if ($mode === '1') {
    $value = rt_ask('Unix timestamp');
    if (!preg_match('/^-?\d+$/', $value)) { rt_error('Timestamp harus berupa integer.'); exit(1); }
    $time = (int)$value;
} elseif ($mode === '2') {
    $value = rt_ask('Tanggal (contoh: 2026-12-30 12:00:00)');
    $time = strtotime($value);
    if ($time === false) { rt_error('Format tanggal tidak dikenali.'); exit(1); }
} else { rt_error('Mode tidak valid.'); exit(1); }
rt_out('Unix', (string)$time);
rt_out('UTC', gmdate('Y-m-d H:i:s', $time) . ' UTC');
rt_out('Local', date('Y-m-d H:i:s T', $time));

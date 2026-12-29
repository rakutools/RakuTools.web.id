<?php
declare(strict_types=1);
require_once __DIR__ . '/cli.php';
rt_banner('UUID v4 Generator');
$bytes = random_bytes(16);
$bytes[6] = chr((ord($bytes[6]) & 0x0f) | 0x40);
$bytes[8] = chr((ord($bytes[8]) & 0x3f) | 0x80);
$hex = bin2hex($bytes);
$uuid = sprintf('%s-%s-%s-%s-%s', substr($hex,0,8), substr($hex,8,4), substr($hex,12,4), substr($hex,16,4), substr($hex,20,12));
rt_ok('UUID v4 berhasil dibuat.');
rt_out('UUID', $uuid);

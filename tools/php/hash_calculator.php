<?php
declare(strict_types=1);
require_once __DIR__ . '/cli.php';
rt_banner('Hash Calculator');
$value = rt_ask('Teks yang akan di-hash');
rt_out('SHA-256', hash('sha256', $value));
rt_out('SHA-512', hash('sha512', $value));
rt_out('SHA3-256', hash('sha3-256', $value));
echo "\n" . rt_color('Hash biasa bukan pengganti password_hash() untuk penyimpanan password.', RT_YELLOW) . "\n";

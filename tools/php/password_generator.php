<?php
declare(strict_types=1);
require_once __DIR__ . '/cli.php';
rt_banner('Secure Password Generator');
$length = (int)rt_ask('Panjang password (8-128)', '20');
if ($length < 8 || $length > 128) { rt_error('Panjang harus 8 sampai 128.'); exit(1); }
$alphabet = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()-_=+';
$password = '';
for ($i = 0, $max = strlen($alphabet) - 1; $i < $length; $i++) $password .= $alphabet[random_int(0, $max)];
rt_ok('Password dibuat menggunakan random_int().');
rt_out('Password', $password);
echo rt_color('Simpan di password manager. Jangan gunakan ulang password.', RT_DIM) . "\n";

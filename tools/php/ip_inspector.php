<?php
declare(strict_types=1);
require_once __DIR__ . '/cli.php';
rt_banner('IP Address Inspector');
$ip = trim(rt_ask('Alamat IPv4 atau IPv6'));
$packed = @inet_pton($ip);
if ($packed === false) { rt_error('Alamat IP tidak valid.'); exit(1); }
$public = filter_var($ip, FILTER_VALIDATE_IP, FILTER_FLAG_NO_PRIV_RANGE | FILTER_FLAG_NO_RES_RANGE) !== false;
rt_out('Address', inet_ntop($packed) ?: $ip);
rt_out('Version', strlen($packed) === 4 ? 'IPv4' : 'IPv6');
rt_out('Scope', $public ? 'Public (berdasarkan filter PHP)' : 'Private / reserved / special-use');
rt_out('Packed bytes', bin2hex($packed));
echo "\n" . rt_color('Pemeriksaan lokal saja; tidak melakukan lookup atau koneksi jaringan.', RT_DIM) . "\n";

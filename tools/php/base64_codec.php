<?php
declare(strict_types=1);
require_once __DIR__ . '/cli.php';
rt_banner('Base64 Codec');
$mode = strtolower(rt_ask('Mode (e=encode / d=decode)', 'e'));
$value = rt_ask('Teks input');
if ($mode === 'e' || $mode === 'encode') $result = base64_encode($value);
elseif ($mode === 'd' || $mode === 'decode') { $result = base64_decode($value, true); if ($result === false) { rt_error('Input bukan Base64 valid.'); exit(1); } }
else { rt_error('Mode harus e atau d.'); exit(1); }
rt_out('Hasil', $result);

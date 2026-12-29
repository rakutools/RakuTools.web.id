<?php
declare(strict_types=1);
require_once __DIR__ . '/cli.php';
rt_banner('URL Component Codec');
$mode = strtolower(rt_ask('Mode (e=encode / d=decode)', 'e'));
$value = rt_ask('Masukkan komponen URL');
if ($mode === 'e' || $mode === 'encode') $result = rawurlencode($value);
elseif ($mode === 'd' || $mode === 'decode') $result = rawurldecode($value);
else { rt_error('Mode harus e atau d.'); exit(1); }
rt_out('Hasil', $result);

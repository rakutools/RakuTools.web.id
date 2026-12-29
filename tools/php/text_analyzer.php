<?php
declare(strict_types=1);
require_once __DIR__ . '/cli.php';
rt_banner('Text Statistics Analyzer');
$text = rt_ask('Masukkan teks');
$chars = function_exists('mb_strlen') ? mb_strlen($text, 'UTF-8') : strlen($text);
$words = preg_split('/\s+/u', trim($text), -1, PREG_SPLIT_NO_EMPTY);
$lines = $text === '' ? 0 : substr_count($text, "\n") + 1;
rt_out('Characters', (string)$chars);
rt_out('Bytes (UTF-8)', (string)strlen($text));
rt_out('Words', (string)count($words ?: []));
rt_out('Lines', (string)$lines);
rt_out('Whitespace', (string)preg_match_all('/\s/u', $text));

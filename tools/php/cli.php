<?php
declare(strict_types=1);
/* RakuTools PHP CLI shared interface
 * Originally created by RakuTools — https://rakutools.web.id
 */
if (PHP_SAPI !== 'cli') { http_response_code(404); exit("Not found\n"); }
const RT_RESET = "\033[0m";
const RT_CYAN = "\033[36m";
const RT_GREEN = "\033[32m";
const RT_YELLOW = "\033[33m";
const RT_RED = "\033[31m";
const RT_DIM = "\033[2m";
function rt_color(string $value, string $color): string {
    return (getenv('NO_COLOR') !== false || getenv('TERM') === 'dumb') ? $value : $color . $value . RT_RESET;
}
function rt_banner(string $tool): void {
    echo "\n" . rt_color("╭──────────────────────────────────────────────╮", RT_CYAN) . "\n";
    echo rt_color("│ RakuTools :: PHP CLI", RT_CYAN) . "\n";
    echo rt_color("│ " . $tool, RT_GREEN) . "\n";
    echo rt_color("╰──────────────────────────────────────────────╯", RT_CYAN) . "\n";
    echo rt_color("https://rakutools.web.id", RT_DIM) . "\n\n";
}
function rt_ask(string $label, string $default = ''): string {
    echo rt_color($label, RT_YELLOW) . ($default !== '' ? " [{$default}]" : '') . ": ";
    $value = fgets(STDIN);
    if ($value === false) return $default;
    $value = trim($value);
    return $value === '' ? $default : $value;
}
function rt_out(string $label, string $value): void { echo rt_color(str_pad($label, 18), RT_CYAN) . $value . "\n"; }
function rt_error(string $message): void { fwrite(STDERR, rt_color("[!] " . $message . "\n", RT_RED)); }
function rt_ok(string $message): void { echo rt_color("[+] " . $message . "\n", RT_GREEN); }
function rt_pause(): void { echo "\n" . rt_color("Tekan Enter untuk kembali...", RT_DIM); fgets(STDIN); }

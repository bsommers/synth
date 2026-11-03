<?php
declare(strict_types=1);

const ALLOWED_PARTNER_HOSTS = ["api.example.com" => true, "cdn.example.org" => true];

function fetchPartnerCatalog(string $rawUrl): string {
    $parts = parse_url($rawUrl);
    if (!is_array($parts) || ($parts["scheme"] ?? "") !== "https") {
        throw new InvalidArgumentException("HTTPS scheme required");
    }
    $host = strtolower($parts["host"] ?? "");
    if (!isset(ALLOWED_PARTNER_HOSTS[$host]) || isset($parts["port"])) {
        throw new RuntimeException("Untrusted outbound host or port");
    }
    $path = $parts["path"] ?? "/";
    $safeUrl = "https://" . $host . $path;
    return (string) file_get_contents($safeUrl);
}

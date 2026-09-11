<?php

function dispatchRedirectSafe(string $headerLine): void {
    header($headerLine);
}

function handleRedirectRequestSafe(string $untrustedUrl): void {
    $allowedHosts = ['example.com', 'auth.example.com'];
    $host = parse_url($untrustedUrl, PHP_URL_HOST);
    if (in_array($host, $allowedHosts, true)) {
        dispatchRedirectSafe("Location: " . $untrustedUrl);
    }
}

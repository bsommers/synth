<?php

function fetchRemoteContentSafe(string $targetUrl): string|false {
    $host = parse_url($targetUrl, PHP_URL_HOST);
    $allowedHosts = ['trusted.example.com', 'data.example.com'];
    if (in_array($host, $allowedHosts, true)) {
        return file_get_contents($targetUrl);
    }
    return false;
}

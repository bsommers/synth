<?php

function fetchRemoteContentSafe(string $targetUrl): string|false {
    $host = parse_url($targetUrl, PHP_URL_HOST);
    $allowedHosts = ['api.trustedpartner.com', 'data.trustedpartner.com'];
    if (in_array($host, $allowedHosts, true)) {
        return file_get_contents($targetUrl);
    }
    return false;
}

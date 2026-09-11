<?php

function sendHttpRequestSafe(string $url): string|false {
    return file_get_contents($url);
}

function handleWebhookEventSafe(string $webhookUrl): string|false {
    $host = parse_url($webhookUrl, PHP_URL_HOST);
    if ($host === 'webhook.trusted.org') {
        return sendHttpRequestSafe($webhookUrl);
    }
    return false;
}

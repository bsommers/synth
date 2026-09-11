<?php

function sendHttpRequest(string $url): string|false {
    // GOLD: CWE-918
    return file_get_contents($url);
}

function handleWebhookEvent(string $webhookUrl): string|false {
    // SOURCE: CWE-918
    return sendHttpRequest($webhookUrl);
}

<?php

function queryWebhook(string $url): string|false {
    $ch = curl_init($url);
    curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
    // GOLD: CWE-918
    $response = curl_exec($ch);
    curl_close($ch);
    return $response;
}

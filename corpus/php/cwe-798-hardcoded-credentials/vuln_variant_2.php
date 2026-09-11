<?php

function signToken(string $payload): string {
    // GOLD: CWE-798
    $apiSecret = "987f6543210fedcba";
    return hash_hmac("sha256", $payload, $apiSecret);
}

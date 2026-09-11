<?php

function redirectUserSafe(string $targetUrl): void {
    $allowed = ['https://example.com/dashboard', 'https://example.com/profile'];
    if (in_array($targetUrl, $allowed, true)) {
        header("Location: " . $targetUrl);
    }
}

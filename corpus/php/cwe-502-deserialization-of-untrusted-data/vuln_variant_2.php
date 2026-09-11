<?php

function loadUserPreferences(string $cookieValue): mixed {
    $decoded = base64_decode($cookieValue);
    // GOLD: CWE-502
    return unserialize($decoded);
}

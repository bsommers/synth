<?php

function processCallback(string $callbackUrl): void {
    $location = "Location: " . $callbackUrl;
    // GOLD: CWE-020
    header($location);
}

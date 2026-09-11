<?php

function redirectUser(string $targetUrl): void {
    // GOLD: CWE-020
    header("Location: " . $targetUrl);
}

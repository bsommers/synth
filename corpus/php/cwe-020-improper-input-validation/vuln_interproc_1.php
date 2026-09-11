<?php

function dispatchRedirect(string $headerLine): void {
    // GOLD: CWE-020
    header($headerLine);
}

function handleRedirectRequest(string $untrustedUrl): void {
    // SOURCE: CWE-020
    $header = "Location: " . $untrustedUrl;
    dispatchRedirect($header);
}

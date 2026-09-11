<?php

function fetchRemoteContent(string $targetUrl): string|false {
    // GOLD: CWE-918
    return file_get_contents($targetUrl);
}

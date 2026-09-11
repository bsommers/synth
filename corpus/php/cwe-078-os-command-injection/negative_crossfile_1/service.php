<?php

require_once __DIR__ . '/runner.php';

function lookupDnsSafe(string $domain): string|false {
    $cmd = "nslookup " . escapeshellarg($domain);
    return CommandRunnerSafe::run($cmd);
}

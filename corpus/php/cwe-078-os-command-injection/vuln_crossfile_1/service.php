<?php

require_once __DIR__ . '/runner.php';

function lookupDns(string $domain): string|false {
    // SOURCE: CWE-078
    $cmd = "nslookup " . $domain;
    return CommandRunner::run($cmd);
}

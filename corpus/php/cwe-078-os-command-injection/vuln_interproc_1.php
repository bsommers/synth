<?php

function executeShellCommand(string $cmd): string|false {
    // GOLD: CWE-078
    return shell_exec($cmd);
}

function handlePingRequest(string $host): string|false {
    // SOURCE: CWE-078
    $cmd = "ping -c 2 " . $host;
    return executeShellCommand($cmd);
}

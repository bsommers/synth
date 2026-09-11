<?php

function executeShellCommandSafe(string $cmd): string|false {
    return shell_exec($cmd);
}

function handlePingRequestSafe(string $host): string|false {
    $safeHost = escapeshellarg($host);
    $cmd = "ping -c 2 " . $safeHost;
    return executeShellCommandSafe($cmd);
}

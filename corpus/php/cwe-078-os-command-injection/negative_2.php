<?php

function pingHostSafe(string $host): string|false {
    $safeHost = escapeshellarg($host);
    $cmd = "ping -c 1 " . $safeHost;
    return shell_exec($cmd);
}

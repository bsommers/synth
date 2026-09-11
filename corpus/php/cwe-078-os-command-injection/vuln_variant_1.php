<?php

function pingHost(string $host): string|false {
    $cmd = "ping -c 1 " . $host;
    // GOLD: CWE-078
    return shell_exec($cmd);
}

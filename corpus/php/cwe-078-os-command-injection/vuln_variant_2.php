<?php

function listDirectory(string $path): array {
    $output = [];
    $cmd = "ls -la " . $path;
    // GOLD: CWE-078
    exec($cmd, $output);
    return $output;
}

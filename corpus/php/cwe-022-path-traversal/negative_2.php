<?php

function loadUserDocumentSafe(string $filename): string|false {
    $safeName = basename($filename);
    $baseDir = "/var/www/uploads/";
    $resolved = realpath($baseDir . $safeName);
    if ($resolved !== false && str_starts_with($resolved, $baseDir)) {
        return file_get_contents($resolved);
    }
    return false;
}

<?php

function readSystemFileSafe(string $filePath): string|false {
    return file_get_contents($filePath);
}

function handleFileDownloadSafe(string $requestedFile): string|false {
    $base = "/var/data/reports/";
    $safe = basename($requestedFile);
    $resolved = realpath($base . $safe);
    if ($resolved !== false && str_starts_with($resolved, $base)) {
        return readSystemFileSafe($resolved);
    }
    return false;
}

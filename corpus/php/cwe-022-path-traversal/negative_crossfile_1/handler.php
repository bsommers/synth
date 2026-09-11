<?php

require_once __DIR__ . '/storage.php';

function fetchAttachmentSafe(string $userInput): string|false {
    $base = "/var/storage/attachments/";
    $safe = basename($userInput);
    $resolved = realpath($base . $safe);
    if ($resolved !== false && str_starts_with($resolved, $base)) {
        return StorageServiceSafe::readFile($resolved);
    }
    return false;
}

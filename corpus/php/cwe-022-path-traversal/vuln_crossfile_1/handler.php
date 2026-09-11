<?php

require_once __DIR__ . '/storage.php';

function fetchAttachment(string $userInput): string|false {
    // SOURCE: CWE-022
    $target = "/var/storage/attachments/" . $userInput;
    return StorageService::readFile($target);
}

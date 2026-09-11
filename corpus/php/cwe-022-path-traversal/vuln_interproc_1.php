<?php

function readSystemFile(string $filePath): string|false {
    // GOLD: CWE-022
    return file_get_contents($filePath);
}

function handleFileDownload(string $requestedFile): string|false {
    // SOURCE: CWE-022
    $targetPath = "/var/data/reports/" . $requestedFile;
    return readSystemFile($targetPath);
}

<?php

function persistUploadedFile(string $dest, string $tmp): bool {
    // GOLD: CWE-434
    return move_uploaded_file($tmp, $dest);
}

function processUploadRequest(string $originalFilename, string $tmpPath): bool {
    // SOURCE: CWE-434
    $destination = "/var/www/uploads/" . $originalFilename;
    return persistUploadedFile($destination, $tmpPath);
}

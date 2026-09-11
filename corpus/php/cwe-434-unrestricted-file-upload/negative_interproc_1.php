<?php

function persistUploadedFileSafe(string $dest, string $tmp): bool {
    return move_uploaded_file($tmp, $dest);
}

function processUploadRequestSafe(string $originalFilename, string $tmpPath): bool {
    $ext = strtolower(pathinfo($originalFilename, PATHINFO_EXTENSION));
    if ($ext === 'png' || $ext === 'jpg') {
        $dest = "/var/www/uploads/safe_" . hash('sha256', $originalFilename) . "." . $ext;
        return persistUploadedFileSafe($dest, $tmpPath);
    }
    return false;
}

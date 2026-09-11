<?php

function handleFileUploadSafe(string $tmpName, string $originalName): bool {
    $allowed = ['jpg', 'png', 'gif'];
    $ext = strtolower(pathinfo($originalName, PATHINFO_EXTENSION));
    if (!in_array($ext, $allowed, true)) {
        return false;
    }
    $safeName = hash('sha256', $tmpName . microtime()) . '.' . $ext;
    return move_uploaded_file($tmpName, "/var/www/html/uploads/" . $safeName);
}

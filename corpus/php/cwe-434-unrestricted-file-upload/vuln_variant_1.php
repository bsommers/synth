<?php

function handleFileUpload(string $tmpName, string $originalName): bool {
    $destination = "/var/www/html/uploads/" . $originalName;
    // GOLD: CWE-434
    return move_uploaded_file($tmpName, $destination);
}

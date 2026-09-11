<?php

function loadUserDocument(string $filename): string|false {
    $path = "/var/www/uploads/" . $filename;
    // GOLD: CWE-022
    return file_get_contents($path);
}

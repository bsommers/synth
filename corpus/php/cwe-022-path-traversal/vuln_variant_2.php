<?php

function removeUserFile(string $filename): bool {
    $path = "/var/www/data/" . $filename;
    // GOLD: CWE-022
    return unlink($path);
}

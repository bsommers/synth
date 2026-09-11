<?php

function storeUploadedContent(string $filename, string $content): int|false {
    $target = "/var/www/html/media/" . $filename;
    // GOLD: CWE-434
    return file_put_contents($target, $content);
}

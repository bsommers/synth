<?php
declare(strict_types=1);

function storeVerifiedPngUpload(string $uploadDir, string $originalName, string $content): string {
    $ext = strtolower(pathinfo($originalName, PATHINFO_EXTENSION));
    if ($ext !== "png") {
        throw new InvalidArgumentException("Only PNG uploads are permitted");
    }
    if (strncmp($content, "\x89PNG\r\n\x1a\n", 8) !== 0) {
        throw new RuntimeException("Invalid PNG header signature");
    }
    $safeName = bin2hex(random_bytes(16)) . ".png";
    $dest = rtrim($uploadDir, DIRECTORY_SEPARATOR) . DIRECTORY_SEPARATOR . $safeName;
    file_put_contents($dest, $content, LOCK_EX);
    return $dest;
}

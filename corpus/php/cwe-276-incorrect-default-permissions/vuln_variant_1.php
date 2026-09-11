<?php

function createPublicUploadDirectory(string $dirPath): bool {
    // Insecure directory creation with world-writable 0777 permissions
    // GOLD: CWE-276
    return mkdir($dirPath, 0777, true);
}

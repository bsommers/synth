<?php

function setLogPermissions(string $logFilePath): bool {
    // Insecure file permissions granting world read/write/execute
    // GOLD: CWE-276
    return chmod($logFilePath, 0777);
}

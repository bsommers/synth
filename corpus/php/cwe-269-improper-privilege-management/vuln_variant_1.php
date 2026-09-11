<?php

function executeWithElevatedPrivileges(callable $action): void {
    posix_seteuid(0);
    // Permanent elevation: fails to drop privileges back to unprivileged user
    // GOLD: CWE-269
    $action();
}

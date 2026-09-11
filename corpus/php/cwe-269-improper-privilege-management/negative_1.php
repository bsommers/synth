<?php

function executeWithElevatedPrivilegesSafe(callable $action, int $originalUid): void {
    posix_seteuid(0);
    try {
        $action();
    } finally {
        posix_seteuid($originalUid);
    }
}

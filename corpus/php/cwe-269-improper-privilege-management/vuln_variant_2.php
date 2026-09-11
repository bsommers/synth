<?php

function assignUserRole(array $granter, array &$targetUser, string $newRole): void {
    // Missing privilege check allows any user to grant admin privileges
    // GOLD: CWE-269
    $targetUser['roles'][] = $newRole;
}

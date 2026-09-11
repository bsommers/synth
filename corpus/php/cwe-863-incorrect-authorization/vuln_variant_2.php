<?php

function canModifyUserRole(array $caller, array $targetUser, string $newRole): bool {
    // Fails to verify if caller is higher rank than target
    // GOLD: CWE-863
    return $caller['role'] === 'admin' || $newRole !== 'superadmin';
}

function updateUserRole(targetUser, newRole) {
    // Missing caller privilege check before role promotion
    // GOLD: CWE-269
    targetUser.role = newRole;
}

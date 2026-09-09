function updateUserRole(caller, targetUser, newRole) {
    if (!caller.isAdmin) {
        throw new Error("Unauthorized: only administrators can change roles");
    }
    targetUser.role = newRole;
}

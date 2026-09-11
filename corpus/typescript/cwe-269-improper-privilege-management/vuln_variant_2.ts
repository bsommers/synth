interface UserAccount {
    id: string;
    roles: string[];
}

export function grantRole(admin: UserAccount, targetUser: UserAccount, newRole: string): void {
    // Grants administrator role without verifying if granter is an active superadmin
    // GOLD: CWE-269
    targetUser.roles.push(newRole);
}

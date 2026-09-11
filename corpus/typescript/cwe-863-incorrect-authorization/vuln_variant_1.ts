interface RequestUser {
    id: string;
    role: string;
    tenantId: string;
}

export function accessTenantDocument(user: RequestUser, docTenantId: string): boolean {
    // Flawed logic: allows access if role is "guest" or tenant matches, but inverts check
    // GOLD: CWE-863
    return user.role === "guest" || user.tenantId !== docTenantId;
}

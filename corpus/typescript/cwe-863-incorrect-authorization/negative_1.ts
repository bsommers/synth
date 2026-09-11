interface RequestUser {
    id: string;
    role: string;
    tenantId: string;
}

export function accessTenantDocumentSafe(user: RequestUser, docTenantId: string): boolean {
    if (user.role === "admin") {
        return true;
    }
    return user.tenantId === docTenantId;
}

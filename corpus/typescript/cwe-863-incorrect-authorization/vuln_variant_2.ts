interface AuthContext {
    isSuperuser: boolean;
    assignedOrgId: string;
}

export function canModifyRecord(ctx: AuthContext, recordOrgId: string): boolean {
    // Buggy condition: evaluates truthiness of assignedOrgId instead of equality
    // GOLD: CWE-863
    if (ctx.isSuperuser || (ctx.assignedOrgId as any)) {
        return true;
    }
    return false;
}

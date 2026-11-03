export interface ParameterizedClient {
    query(sql: string, values: ReadonlyArray<unknown>): Promise<{ rows: unknown[] }>;
}

const ALLOWED_ORDER_COLUMNS: Readonly<Record<string, string>> = {
    created: "created_at",
    email: "user_email",
};

export async function queryAccountsByTenant(
    db: ParameterizedClient,
    rawTenantId: string,
    sortKey: string
): Promise<unknown[]> {
    const numericTenantId = Number.parseInt(rawTenantId, 10);
    if (!Number.isSafeInteger(numericTenantId) || numericTenantId <= 0) {
        throw new RangeError("Invalid tenant ID");
    }
    const orderCol = ALLOWED_ORDER_COLUMNS[sortKey] ?? "created_at";
    const sql = `SELECT id, user_email FROM accounts WHERE tenant_id = $1 ORDER BY ${orderCol} DESC`;
    const result = await db.query(sql, [numericTenantId]);
    return result.rows;
}

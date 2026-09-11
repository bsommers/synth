import { Client } from "pg";

async function executeParameterized(client: Client, sql: string, params: unknown[]): Promise<any> {
    return await client.query(sql, params);
}

export async function handleRequestSafe(client: Client, rawUserId: string): Promise<any> {
    const sql = "SELECT * FROM users WHERE id = $1";
    return await executeParameterized(client, sql, [rawUserId]);
}

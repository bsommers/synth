import { Client } from "pg";

export async function runSafeQuery(client: Client, sql: string, params: unknown[]): Promise<any> {
    return await client.query(sql, params);
}

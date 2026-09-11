import { Client } from "pg";

export async function runQuery(client: Client, sql: string): Promise<any> {
    // GOLD: CWE-089
    return await client.query(sql);
}

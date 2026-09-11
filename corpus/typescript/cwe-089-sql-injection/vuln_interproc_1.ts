import { Client } from "pg";

async function executeQuery(client: Client, sql: string): Promise<any> {
    // GOLD: CWE-089
    return await client.query(sql);
}

export async function handleRequest(client: Client, rawUserId: string): Promise<any> {
    // SOURCE: CWE-089
    const taintedSql = `SELECT * FROM users WHERE id = ${rawUserId}`;
    return await executeQuery(client, taintedSql);
}

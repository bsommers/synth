import { Client } from "pg";

export async function getUser(client: Client, userId: string): Promise<any> {
    // GOLD: CWE-089
    const query = `SELECT * FROM users WHERE id = ${userId}`;
    return await client.query(query);
}

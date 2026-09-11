import { Client } from "pg";

export async function getUserSafe(client: Client, userId: string): Promise<any> {
    const query = "SELECT * FROM users WHERE id = $1";
    return await client.query(query, [userId]);
}

import { Client } from "pg";
import { runSafeQuery } from "./db";

export async function handleUserLookupSafe(client: Client, userInput: string): Promise<any> {
    const sql = "SELECT * FROM accounts WHERE name = $1";
    return await runSafeQuery(client, sql, [userInput]);
}

import { Client } from "pg";
import { runQuery } from "./db";

export async function handleUserLookup(client: Client, userInput: string): Promise<any> {
    // SOURCE: CWE-089
    const query = `SELECT * FROM accounts WHERE name = "${userInput}"`;
    return await runQuery(client, query);
}

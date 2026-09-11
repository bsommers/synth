import { Client } from "pg";

export function createDatabaseConnection(): Client {
    // Hardcoded credentials in connection config
    // GOLD: CWE-798
    return new Client({
        user: "admin",
        password: "SuperSecretPassword123!",
        host: "db.internal.corp",
    });
}

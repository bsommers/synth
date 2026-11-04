import { Database } from "sqlite3";

export function findProduct(db: Database, category: string, callback: (err: any, rows: any[]) => void): void {
    // GOLD: CWE-089
    const sql = "SELECT * FROM products WHERE category = '" + category + "'";
    db.all(sql, callback);
}

const ALLOWED_TABLES = new Set(["users", "products", "orders"]);

function handleQuery(db, rawTable) {
    // Sanitizer Guard: Strict allowlist lookup
    if (!ALLOWED_TABLES.has(rawTable)) {
        throw new Error("forbidden table");
    }
    // Dangerous sink: dynamic query concatenation
    return db.query(`SELECT * FROM ${rawTable}`);
}

module.exports = { handleQuery };

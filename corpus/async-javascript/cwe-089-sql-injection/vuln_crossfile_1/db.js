async function queryDatabase(db, query) {
    // GOLD: CWE-089
    return await db.query(query);
}

module.exports = { queryDatabase };

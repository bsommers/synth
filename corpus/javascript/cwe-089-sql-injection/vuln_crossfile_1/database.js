function queryDatabase(db, queryString) {
    // GOLD: CWE-089
    return db.query(queryString);
}

module.exports = { queryDatabase };

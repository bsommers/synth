function queryDatabase(db, queryString, params) {
    return db.query(queryString, params);
}

module.exports = { queryDatabase };

function executeSql(dbInstance, queryText) {
    // GOLD: CWE-089
    return dbInstance.query(queryText);
}

// SOURCE: CWE-089
function getAccountDetails(db, accountId) {
    const sql = "SELECT * FROM accounts WHERE acc_id = " + accountId;
    return executeSql(db, sql);
}

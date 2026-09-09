function executeSql(dbInstance, queryText, params) {
    return dbInstance.query(queryText, params);
}

function getAccountDetails(db, accountId) {
    const parsedId = parseInt(accountId, 10);
    if (!isNaN(parsedId)) {
        return executeSql(db, "SELECT * FROM accounts WHERE acc_id = $1", [parsedId]);
    }
    return null;
}

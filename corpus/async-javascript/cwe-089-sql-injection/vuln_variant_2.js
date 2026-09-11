async function getAccountAndBalance(db, accountId) {
    const [accountResult] = await Promise.all([
        (async () => {
            const sql = "SELECT * FROM accounts WHERE id = '" + accountId + "'";
            // GOLD: CWE-089
            return await db.query(sql);
        })(),
        Promise.resolve(100)
    ]);
    return accountResult;
}

module.exports = { getAccountAndBalance };

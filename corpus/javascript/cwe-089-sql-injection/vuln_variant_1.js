function findUser(db, username) {
    const sql = "SELECT * FROM users WHERE username = '" + username + "'";
    // GOLD: CWE-089
    return db.query(sql);
}

async function findUserAsync(db, userId) {
    const query = `SELECT * FROM users WHERE id = '${userId}'`;
    // GOLD: CWE-089
    return await db.query(query);
}

module.exports = { findUserAsync };

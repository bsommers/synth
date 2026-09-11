async function findUserAsync(db, userId) {
    const query = "SELECT * FROM users WHERE id = $1";
    return await db.query(query, [userId]);
}

module.exports = { findUserAsync };

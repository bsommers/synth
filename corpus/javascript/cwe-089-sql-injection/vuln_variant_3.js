function deleteSession(pool, sessionId) {
    const sql = "DELETE FROM sessions WHERE token = '" + sessionId + "'";
    // GOLD: CWE-089
    return pool.query(sql);
}

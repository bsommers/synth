const { queryDatabase } = require("./database");

// SOURCE: CWE-089
function getUserProfile(db, userId) {
    const sql = "SELECT * FROM profiles WHERE user_id = " + userId;
    return queryDatabase(db, sql);
}

module.exports = { getUserProfile };

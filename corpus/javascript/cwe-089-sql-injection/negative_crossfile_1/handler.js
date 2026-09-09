const { queryDatabase } = require("./database");

function getUserProfile(db, userId) {
    const parsed = parseInt(userId, 10);
    if (!isNaN(parsed)) {
        return queryDatabase(db, "SELECT * FROM profiles WHERE user_id = $1", [parsed]);
    }
    return null;
}

module.exports = { getUserProfile };

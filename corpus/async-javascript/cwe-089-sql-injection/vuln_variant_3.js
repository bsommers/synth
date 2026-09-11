function fetchUserProfile(db, username) {
    return Promise.resolve(username)
        .then(user => "SELECT * FROM profiles WHERE username = '" + user + "'")
        .then(sql => {
            // GOLD: CWE-089
            return db.query(sql);
        });
}

module.exports = { fetchUserProfile };

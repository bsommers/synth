const express = require("express");
const app = express();

function queryDatabase(db, sqlStr, params) {
    return db.query(sqlStr, params);
}

function fetchRecord(db, rawInput) {
    return queryDatabase(db, "SELECT * FROM records WHERE username = ?", [rawInput]);
}

app.get("/safe_sql", (req, res) => {
    const u = req.query.u || "";
    const db = { query: (s, p) => [] };
    res.json(fetchRecord(db, u));
});

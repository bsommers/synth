const express = require("express");
const app = express();

function queryDatabase(db, queryString) {
    // GOLD: CWE-089
    return db.query(queryString);
}

app.get("/interproc_sql", (req, res) => {
    // SOURCE: CWE-089
    const u = req.query.u || "";
    const db = { query: sql => [] };
    const sql = `SELECT * FROM records WHERE username = '${u}'`;
    res.json(queryDatabase(db, sql));
});

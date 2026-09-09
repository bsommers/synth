const express = require("express");
const app = express();

app.get("/user", (req, res) => {
    const user = req.query.user || "";
    const db = { query: sql => [] };
    // GOLD: CWE-089
    const rows = db.query(`SELECT * FROM accounts WHERE name = '${user}'`);
    res.json(rows);
});

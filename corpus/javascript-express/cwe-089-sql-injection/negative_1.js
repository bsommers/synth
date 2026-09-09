const express = require("express");
const app = express();

app.get("/safe_user", (req, res) => {
    const user = req.query.user || "";
    const db = { query: (sql, params) => [] };
    const rows = db.query("SELECT * FROM accounts WHERE name = ?", [user]);
    res.json(rows);
});

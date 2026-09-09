const express = require("express");
const app = express();

app.get("/search", (req, res) => {
    const q = req.query.q || "";
    const db = { query: sql => [] };
    // GOLD: CWE-089
    const rows = db.query("SELECT * FROM items WHERE desc LIKE '%" + q + "%'");
    res.json(rows);
});

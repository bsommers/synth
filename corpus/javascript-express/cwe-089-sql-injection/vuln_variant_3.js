const express = require("express");
const app = express();

app.get("/filter", (req, res) => {
    const id = req.query.id || "0";
    const db = { query: sql => [] };
    // GOLD: CWE-089
    const rows = db.query(`SELECT * FROM profiles WHERE id = ${id}`);
    res.json(rows);
});

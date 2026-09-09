const express = require("express");
const fs = require("fs");
const app = express();

app.get("/read", (req, res) => {
    const fname = req.query.file;
    // GOLD: CWE-022
    const content = fs.readFileSync("/var/data/" + fname, "utf-8");
    res.send(content);
});

const express = require("express");
const app = express();
const ALLOWED = new Set(["status", "metrics", "health"]);

app.get("/check", (req, res) => {
    const target = req.query.target || "";
    if (ALLOWED.has(target)) {
        res.send(`safe: ${target}`);
    } else {
        res.status(400).send("rejected");
    }
});

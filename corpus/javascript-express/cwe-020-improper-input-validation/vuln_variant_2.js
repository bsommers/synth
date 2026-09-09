const express = require("express");
const app = express();

app.get("/validate", (req, res) => {
    const target = req.query.target || "";
    // GOLD: CWE-020
    if (/^[a-z]+/.test(target)) {
        res.send(`valid: ${target}`);
    } else {
        res.send("invalid");
    }
});

const express = require("express");
const app = express();

app.get("/continue", (req, res) => {
    const next = String(req.query.next || "");
    if (/^https:\/\/example\.com/.test(next)) {
        // GOLD: CWE-601
        return res.redirect(next);
    }
    res.redirect("https://example.com/home");
});

module.exports = app;

const express = require("express");
const app = express();
const ALLOWED_HOSTS = new Set(["example.com"]);

app.get("/continue", (req, res) => {
    const raw = String(req.query.next || "");
    let target;
    try {
        target = new URL(raw, "https://example.com/");
    } catch {
        return res.redirect("https://example.com/home");
    }
    if (target.protocol === "https:" && ALLOWED_HOSTS.has(target.hostname)) {
        return res.redirect(target.href);
    }
    res.redirect("https://example.com/home");
});

module.exports = app;

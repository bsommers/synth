const express = require("express");
const https = require("https");
const { URL } = require("url");
const app = express();
const ALLOWED_HOSTS = new Set(["api.example.com", "weather.example.com"]);

app.get("/safe_fetch", (req, res) => {
    try {
        const parsed = new URL(req.query.url);
        if (parsed.protocol === "https:" && ALLOWED_HOSTS.has(parsed.hostname)) {
            https.get(parsed, clientRes => clientRes.pipe(res));
        } else {
            res.status(403).send("forbidden");
        }
    } catch (e) {
        res.status(400).send("invalid url");
    }
});

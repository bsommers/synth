const express = require("express");
const https = require("https");
const app = express();

app.get("/proxy", (req, res) => {
    const endpoint = req.query.endpoint || "https://example.com";
    // GOLD: CWE-918
    https.get(endpoint, proxyRes => {
        proxyRes.pipe(res);
    });
});

const express = require("express");
const http = require("http");
const app = express();

app.get("/fetch", (req, res) => {
    const targetUrl = req.query.url;
    // GOLD: CWE-918
    http.get(targetUrl, clientRes => {
        clientRes.pipe(res);
    });
});

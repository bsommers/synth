const express = require("express");
const https = require("https");
const { URL } = require("url");
const app = express();

function requestRemote(urlTarget, res) {
    https.get(urlTarget, clientRes => clientRes.pipe(res));
}

function validateAndFetch(userUrl, res) {
    const parsed = new URL(userUrl);
    if (parsed.protocol !== "https:" || parsed.hostname !== "trusted.example.com") {
        throw new Error("untrusted host");
    }
    requestRemote(parsed, res);
}

app.get("/safe_ssrf", (req, res) => {
    try {
        validateAndFetch(req.query.target || "https://trusted.example.com/api", res);
    } catch (e) {
        res.status(403).send("forbidden");
    }
});

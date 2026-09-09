const express = require("express");
const http = require("http");
const app = express();

function requestRemote(urlTarget, res) {
    // GOLD: CWE-918
    http.get(urlTarget, clientRes => clientRes.pipe(res));
}

app.get("/interproc_ssrf", (req, res) => {
    // SOURCE: CWE-918
    const userUrl = req.query.target || "";
    requestRemote(userUrl, res);
});

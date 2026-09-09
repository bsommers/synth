const express = require("express");
const app = express();

function sendHtmlResponse(res, htmlPayload) {
    // GOLD: CWE-079
    res.send(htmlPayload);
}

app.get("/interproc_xss", (req, res) => {
    // SOURCE: CWE-079
    const q = req.query.q || "";
    const body = `<b>Results for: ${q}</b>`;
    sendHtmlResponse(res, body);
});

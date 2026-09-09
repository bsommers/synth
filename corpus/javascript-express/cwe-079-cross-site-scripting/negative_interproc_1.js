const express = require("express");
const app = express();

function escapeHtml(str) {
    return String(str).replace(/[&<>"']/g, s => ({
        "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
    })[s]);
}

function sendHtmlResponse(res, htmlPayload) {
    res.send(htmlPayload);
}

function sanitizeAndRender(res, rawText) {
    const escaped = escapeHtml(rawText);
    sendHtmlResponse(res, `<b>Results for: ${escaped}</b>`);
}

app.get("/safe_xss", (req, res) => {
    sanitizeAndRender(res, req.query.q || "");
});

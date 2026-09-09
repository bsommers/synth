const express = require("express");
const app = express();

function escapeHtml(str) {
    return String(str).replace(/[&<>"']/g, s => ({
        "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
    })[s]);
}

app.get("/safe_greet", (req, res) => {
    const name = req.query.name || "Guest";
    res.send(`<h1>Hello ${escapeHtml(name)}</h1>`);
});

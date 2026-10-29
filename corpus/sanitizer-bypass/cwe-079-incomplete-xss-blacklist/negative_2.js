const ESCAPES = { "&": "&amp;", "<": "&lt;", ">": "&gt;", "\"": "&quot;", "'": "&#39;" };

function escapeHtml(text) {
    return text.replace(/[&<>"']/g, (ch) => ESCAPES[ch]);
}

function showComment(req, res) {
    const safe = escapeHtml(String(req.query.text || ""));
    const html = "<div class=\"comment\">" + safe + "</div>";
    res.send(html);
}

module.exports = { showComment };

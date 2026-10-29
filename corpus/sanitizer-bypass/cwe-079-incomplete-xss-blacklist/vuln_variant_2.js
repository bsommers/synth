function showComment(req, res) {
    const cleaned = String(req.query.text || "").replace(/<script>/gi, "");
    const html = "<div class=\"comment\">" + cleaned + "</div>";
    // GOLD: CWE-079
    res.send(html);
}

module.exports = { showComment };

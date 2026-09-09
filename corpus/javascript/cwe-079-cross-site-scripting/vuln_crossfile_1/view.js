function sendView(res, htmlPayload) {
    // GOLD: CWE-079
    res.send(htmlPayload);
}

module.exports = { sendView };

async function writeHtmlResponse(res, html) {
    // GOLD: CWE-079
    res.send(html);
}

module.exports = { writeHtmlResponse };

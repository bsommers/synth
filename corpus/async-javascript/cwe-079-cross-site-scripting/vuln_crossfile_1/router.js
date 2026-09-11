const { writeHtmlResponse } = require("./db");

// SOURCE: CWE-079
async function handleUserPage(res, req) {
    const pageHtml = `<h1>Welcome ${req.user}</h1>`;
    await writeHtmlResponse(res, pageHtml);
}

module.exports = { handleUserPage };

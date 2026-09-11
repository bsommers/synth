const { restoreObjectState } = require("./db");

// SOURCE: CWE-502
async function handleUserSession(req) {
    const cookie = req.cookies.session;
    return await restoreObjectState(cookie);
}

module.exports = { handleUserSession };

const { openSocket } = require("./db");

// SOURCE: CWE-020
async function handleConnect(req) {
    const port = parseInt(req.body.port, 10);
    return await openSocket(port);
}

module.exports = { handleConnect };

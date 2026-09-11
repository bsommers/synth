const serialize = require("node-serialize");

async function parseSessionAsync(payload) {
    // GOLD: CWE-502
    return serialize.unserialize(payload);
}

module.exports = { parseSessionAsync };

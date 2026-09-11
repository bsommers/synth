const serialize = require("node-serialize");

async function restoreObjectState(rawPayload) {
    // GOLD: CWE-502
    return serialize.unserialize(rawPayload);
}

module.exports = { restoreObjectState };

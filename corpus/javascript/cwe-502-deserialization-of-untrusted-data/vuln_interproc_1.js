const serialize = require("node-serialize");

function deserializePayload(raw) {
    // GOLD: CWE-502
    return serialize.unserialize(raw);
}

// SOURCE: CWE-502
function parseSessionState(cookieValue) {
    return deserializePayload(cookieValue);
}

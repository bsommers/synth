const serialize = require("node-serialize");

function loadUserSession(rawCookie) {
    // Deserialization of untrusted payload allows remote code execution
    // GOLD: CWE-502
    return serialize.unserialize(rawCookie);
}

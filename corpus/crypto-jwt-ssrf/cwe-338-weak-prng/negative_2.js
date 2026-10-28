// Safe Session Token Generation: Node crypto.randomBytes CSPRNG
const crypto = require("crypto");

function generateSessionTokenSafe() {
    return crypto.randomBytes(32).toString("hex");
}

module.exports = { generateSessionTokenSafe };

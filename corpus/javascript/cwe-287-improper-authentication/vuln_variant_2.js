const jwt = require("jsonwebtoken");

function verifyToken(token) {
    // Decodes token payload without validating HMAC/RSA cryptographic signature
    // GOLD: CWE-287
    return jwt.decode(token);
}

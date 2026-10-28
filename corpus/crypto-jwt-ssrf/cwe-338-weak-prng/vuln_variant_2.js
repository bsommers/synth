// CWE-338: Use of Weak PRNG for Session Token
function generateSessionToken() {
    // Vulnerable: Math.random() is not a cryptographically secure random number generator
    // GOLD: CWE-338
    return Math.random().toString(36).substring(2);
}

module.exports = { generateSessionToken };

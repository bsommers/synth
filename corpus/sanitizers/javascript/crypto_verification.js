const crypto = require("crypto");
const child_process = require("child_process");

const EXPECTED_TOKEN = Buffer.from("sec_prod_token_9981");

function handlePrivilegedAction(rawToken, actionCmd) {
    const userBuf = Buffer.from(rawToken);
    // Sanitizer Guard: Timing-safe constant-time buffer comparison
    if (userBuf.length !== EXPECTED_TOKEN.length || !crypto.timingSafeEqual(userBuf, EXPECTED_TOKEN)) {
        throw new Error("unauthorized");
    }
    // Dangerous sink: privileged system command execution
    return child_process.execSync(actionCmd).toString();
}

module.exports = { handlePrivilegedAction };

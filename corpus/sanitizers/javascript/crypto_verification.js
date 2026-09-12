const crypto = require("crypto");
const child_process = require("child_process");

const EXPECTED_TOKEN = Buffer.from("sec_prod_token_9981");

const ALLOWED_ACTIONS = {
    status: () => child_process.execSync("uptime").toString(),
    ping: () => child_process.execSync("echo pong").toString(),
};

function handlePrivilegedAction(rawToken, actionCmd) {
    const userBuf = Buffer.from(rawToken);
    // Sanitizer Guard: Timing-safe constant-time buffer comparison
    if (userBuf.length !== EXPECTED_TOKEN.length || !crypto.timingSafeEqual(userBuf, EXPECTED_TOKEN)) {
        throw new Error("unauthorized");
    }
    const action = ALLOWED_ACTIONS[actionCmd];
    if (!action) {
        throw new Error(`unknown action: ${actionCmd}`);
    }
    // Dangerous sink: privileged system command execution
    return action();
}

module.exports = { handlePrivilegedAction };

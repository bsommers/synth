const child_process = require("child_process");

function handlePing(rawHost) {
    // Sanitizer Guard: Strict anchored regex match
    if (!/^[a-zA-Z0-9.-]+$/.test(rawHost)) {
        throw new Error("invalid host format");
    }
    // Dangerous sink: shell execution
    return child_process.execSync(`ping -c 1 ${rawHost}`).toString();
}

module.exports = { handlePing };

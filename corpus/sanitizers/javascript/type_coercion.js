const child_process = require("child_process");

function handleRequest(rawCountStr) {
    // Sanitizer Guard: Type coercion converts untrusted string to integer
    const count = parseInt(rawCountStr, 10);
    if (isNaN(count)) throw new Error("not a number");
    // Dangerous sink: system command
    return child_process.execSync(`echo ${count}`).toString();
}

module.exports = { handleRequest };

const util = require("util");
const execFile = util.promisify(require("child_process").execFile);

async function runPing(host) {
    return await execFile("ping", ["-c", "1", host]);
}

module.exports = { runPing };

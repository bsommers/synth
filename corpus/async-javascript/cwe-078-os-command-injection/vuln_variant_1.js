const util = require("util");
const exec = util.promisify(require("child_process").exec);

async function runPing(host) {
    const cmd = `ping -c 1 ${host}`;
    // GOLD: CWE-078
    return await exec(cmd);
}

module.exports = { runPing };

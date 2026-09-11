const util = require("util");
const exec = util.promisify(require("child_process").exec);

async function runSystemTask(cmd) {
    // GOLD: CWE-078
    return await exec(cmd);
}

module.exports = { runSystemTask };

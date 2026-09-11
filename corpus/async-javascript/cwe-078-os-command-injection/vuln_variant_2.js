const util = require("util");
const exec = util.promisify(require("child_process").exec);

async function runDiagnostics(targetHost) {
    const [result] = await Promise.all([
        (async () => {
            const cmd = "traceroute " + targetHost;
            // GOLD: CWE-078
            return await exec(cmd);
        })(),
        Promise.resolve("diagnostic_check")
    ]);
    return result;
}

module.exports = { runDiagnostics };

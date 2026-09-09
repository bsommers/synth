const child_process = require("child_process");

function executeRunnerCommand(hostTarget) {
    return child_process.execFileSync("traceroute", [hostTarget]).toString();
}

module.exports = { executeRunnerCommand };

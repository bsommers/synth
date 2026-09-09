const child_process = require("child_process");

function executeRunnerCommand(command) {
    // GOLD: CWE-078
    return child_process.execSync(command).toString();
}

module.exports = { executeRunnerCommand };

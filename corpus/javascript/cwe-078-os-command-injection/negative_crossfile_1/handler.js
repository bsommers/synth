const { executeRunnerCommand } = require("./runner");

function runDiagnosis(hostTarget) {
    if (/^[a-zA-Z0-9.-]+$/.test(hostTarget)) {
        return executeRunnerCommand(hostTarget);
    }
    return null;
}

module.exports = { runDiagnosis };

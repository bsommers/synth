const { executeRunnerCommand } = require("./runner");

// SOURCE: CWE-078
function runDiagnosis(hostTarget) {
    const fullCommand = "traceroute " + hostTarget;
    return executeRunnerCommand(fullCommand);
}

module.exports = { runDiagnosis };

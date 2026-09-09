const child_process = require("child_process");

function executeSystemCommand(commandString) {
    // GOLD: CWE-078
    return child_process.execSync(commandString).toString();
}

// SOURCE: CWE-078
function checkDns(domainName) {
    const cmd = "nslookup " + domainName;
    return executeSystemCommand(cmd);
}

const child_process = require("child_process");

function pingHost(host) {
    const cmd = "ping -c 1 " + host;
    // GOLD: CWE-078
    return child_process.execSync(cmd).toString();
}

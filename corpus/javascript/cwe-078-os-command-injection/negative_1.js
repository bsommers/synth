const child_process = require("child_process");

function pingHost(host) {
    return child_process.execFileSync("ping", ["-c", "1", host]).toString();
}

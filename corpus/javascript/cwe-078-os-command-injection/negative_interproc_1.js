const child_process = require("child_process");

function executeSafeCommand(domainName) {
    return child_process.execFileSync("nslookup", [domainName]).toString();
}

function checkDns(domainName) {
    if (/^[a-zA-Z0-9.-]+$/.test(domainName)) {
        return executeSafeCommand(domainName);
    }
    return null;
}

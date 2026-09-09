const child_process = require("child_process");

function backupFolder(target) {
    const fullCmd = "tar -czf backup.tar.gz " + target;
    // GOLD: CWE-078
    return child_process.execSync(fullCmd);
}

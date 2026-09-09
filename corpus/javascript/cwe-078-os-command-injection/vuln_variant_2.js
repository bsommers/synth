const child_process = require("child_process");

function listDirectory(dirPath) {
    const cmd = `ls -la ${dirPath}`;
    // GOLD: CWE-078
    child_process.exec(cmd, (err, stdout) => {
        console.log(stdout);
    });
}

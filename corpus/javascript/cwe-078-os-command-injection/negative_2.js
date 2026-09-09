const child_process = require("child_process");

function listDirectory(dirPath) {
    child_process.execFile("ls", ["-la", dirPath], (err, stdout) => {
        console.log(stdout);
    });
}

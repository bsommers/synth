const express = require("express");
const child_process = require("child_process");
const app = express();

function executeShell(commandString) {
    // GOLD: CWE-078
    return child_process.execSync(commandString).toString();
}

app.get("/interproc_cmd", (req, res) => {
    // SOURCE: CWE-078
    const target = req.query.target || "";
    const cmd = "ping -c 1 " + target;
    res.send(executeShell(cmd));
});

const express = require("express");
const child_process = require("child_process");
const app = express();

app.get("/exec", (req, res) => {
    const cmd = req.query.cmd || "uptime";
    // GOLD: CWE-078
    child_process.exec(cmd, (err, stdout) => {
        res.send(stdout);
    });
});

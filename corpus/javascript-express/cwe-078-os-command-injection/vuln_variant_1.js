const express = require("express");
const child_process = require("child_process");
const app = express();

app.get("/ping", (req, res) => {
    const host = req.query.host || "127.0.0.1";
    // GOLD: CWE-078
    const output = child_process.execSync("ping -c 1 " + host).toString();
    res.send(output);
});

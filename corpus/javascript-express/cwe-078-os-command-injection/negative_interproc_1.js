const express = require("express");
const child_process = require("child_process");
const app = express();

function executeSafe(binary, args) {
    return child_process.spawnSync(binary, args).stdout.toString();
}

function validateAndRun(userInput) {
    if (!/^[a-zA-Z0-9.-]+$/.test(userInput)) {
        throw new Error("invalid argument");
    }
    return executeSafe("ping", ["-c", "1", userInput]);
}

app.get("/safe_interproc_cmd", (req, res) => {
    try {
        res.send(validateAndRun(req.query.target || "localhost"));
    } catch (e) {
        res.status(400).send("error");
    }
});

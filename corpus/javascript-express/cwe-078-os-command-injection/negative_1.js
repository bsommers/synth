const express = require("express");
const child_process = require("child_process");
const net = require("net");
const app = express();

app.get("/safe_ping", (req, res) => {
    const host = req.query.host || "127.0.0.1";
    if (!net.isIP(host)) {
        return res.status(400).send("invalid ip");
    }
    const proc = child_process.spawnSync("ping", ["-c", "1", host]);
    res.send(proc.stdout.toString());
});

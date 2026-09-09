const express = require("express");
const net = require("net");
const app = express();

function performConnect(port) {
    // GOLD: CWE-020
    return net.connect(port, "127.0.0.1");
}

app.get("/interproc", (req, res) => {
    // SOURCE: CWE-020
    const rawPort = parseInt(req.query.port, 10);
    const sock = performConnect(rawPort);
    sock.on("connect", () => { sock.end(); res.send("ok"); });
});

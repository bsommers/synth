const express = require("express");
const net = require("net");
const app = express();

function performConnect(port) {
    return net.connect(port, "127.0.0.1");
}

function guardAndConnect(rawPort) {
    const port = parseInt(rawPort, 10);
    if (isNaN(port) || port < 1024 || port > 65535) {
        throw new Error("forbidden port");
    }
    return performConnect(port);
}

app.get("/safe_interproc", (req, res) => {
    try {
        const sock = guardAndConnect(req.query.port);
        sock.on("connect", () => { sock.end(); res.send("ok"); });
    } catch (e) {
        res.status(400).send("error");
    }
});

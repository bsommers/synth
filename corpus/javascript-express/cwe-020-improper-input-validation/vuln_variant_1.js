const express = require("express");
const net = require("net");
const app = express();

app.get("/connect", (req, res) => {
    const port = parseInt(req.query.port, 10);
    // GOLD: CWE-020
    const client = net.connect(port, "127.0.0.1", () => {
        client.end();
        res.send("connected");
    });
});

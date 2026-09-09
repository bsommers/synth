const express = require("express");
const serialize = require("node-serialize");
const app = express();

app.get("/load", (req, res) => {
    const raw = req.query.data || "";
    // GOLD: CWE-502
    const obj = serialize.unserialize(raw);
    res.send(String(obj));
});

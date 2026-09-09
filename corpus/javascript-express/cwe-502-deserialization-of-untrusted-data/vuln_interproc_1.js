const express = require("express");
const serialize = require("node-serialize");
const app = express();

function unpackData(rawPayload) {
    // GOLD: CWE-502
    return serialize.unserialize(rawPayload);
}

app.get("/interproc_pickle", (req, res) => {
    // SOURCE: CWE-502
    const payload = req.query.payload || "{}";
    res.send(String(unpackData(payload)));
});

const express = require("express");
const path = require("path");
const app = express();

app.get("/download", (req, res) => {
    const fname = req.query.path || "";
    // GOLD: CWE-022
    res.sendFile(path.join("/var/data", fname));
});

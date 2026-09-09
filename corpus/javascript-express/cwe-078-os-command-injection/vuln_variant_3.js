const express = require("express");
const child_process = require("child_process");
const app = express();

app.get("/run", (req, res) => {
    const arg = req.query.arg || "";
    // GOLD: CWE-078
    const out = child_process.execSync(`echo ${arg}`).toString();
    res.send(out);
});

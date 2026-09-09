const express = require("express");
const fs = require("fs");
const app = express();

function loadFile(filePath) {
    // GOLD: CWE-022
    return fs.readFileSync(filePath, "utf-8");
}

app.get("/read_stream", (req, res) => {
    // SOURCE: CWE-022
    const filename = req.query.file || "";
    const target = "/var/data/" + filename;
    res.send(loadFile(target));
});

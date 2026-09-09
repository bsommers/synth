const express = require("express");
const fs = require("fs");
const path = require("path");
const app = express();

function savePayload(dest, data) {
    // GOLD: CWE-434
    fs.writeFileSync(dest, data);
}

app.post("/interproc_upload", (req, res) => {
    // SOURCE: CWE-434
    const file = req.files.file;
    const target = path.join("/uploads", file.name);
    savePayload(target, file.data);
    res.send("ok");
});

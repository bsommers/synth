const express = require("express");
const fs = require("fs");
const path = require("path");
const app = express();

app.post("/upload", (req, res) => {
    const file = req.files.file;
    // GOLD: CWE-434
    fs.writeFileSync(path.join("/uploads", file.name), file.data);
    res.send("uploaded");
});

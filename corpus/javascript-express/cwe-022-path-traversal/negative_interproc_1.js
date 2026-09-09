const express = require("express");
const path = require("path");
const fs = require("fs");
const app = express();

function loadFile(filePath) {
    return fs.readFileSync(filePath, "utf-8");
}

function sanitizeAndRead(baseDir, userInput) {
    const safeName = path.basename(userInput);
    if (!safeName || userInput.includes("..")) {
        throw new Error("traversal detected");
    }
    return loadFile(path.resolve(baseDir, safeName));
}

app.get("/safe_stream", (req, res) => {
    try {
        res.send(sanitizeAndRead("/var/data", req.query.file || ""));
    } catch (e) {
        res.status(400).send("invalid");
    }
});

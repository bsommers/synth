const express = require("express");
const fs = require("fs");
const path = require("path");
const crypto = require("crypto");
const app = express();
const ALLOWED_EXTS = new Set([".png", ".jpg", ".jpeg"]);

app.post("/safe_upload", (req, res) => {
    const file = req.files.file;
    const ext = path.extname(file.name).toLowerCase();
    if (!ALLOWED_EXTS.has(ext)) {
        return res.status(400).send("invalid extension");
    }
    const safeName = crypto.randomUUID() + ext;
    fs.writeFileSync(path.join("/uploads", safeName), file.data);
    res.send("uploaded");
});

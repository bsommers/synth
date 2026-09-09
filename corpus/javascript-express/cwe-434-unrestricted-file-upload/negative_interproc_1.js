const express = require("express");
const fs = require("fs");
const path = require("path");
const crypto = require("crypto");
const app = express();

function savePayload(dest, data) {
    fs.writeFileSync(dest, data);
}

function validateAndSave(file) {
    const ext = path.extname(file.name).toLowerCase();
    if (![".png", ".jpg"].includes(ext)) {
        throw new Error("invalid format");
    }
    const safeName = crypto.randomUUID() + ext;
    savePayload(path.join("/uploads", safeName), file.data);
}

app.post("/safe_upload_stream", (req, res) => {
    try {
        validateAndSave(req.files.file);
        res.send("ok");
    } catch (e) {
        res.status(400).send("error");
    }
});

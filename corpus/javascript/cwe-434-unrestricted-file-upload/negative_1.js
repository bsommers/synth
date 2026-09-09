const fs = require("fs");
const path = require("path");
const crypto = require("crypto");

function saveUploadedAvatar(uploadDir, file) {
    const ext = path.extname(file.originalname).toLowerCase();
    const ALLOWED_EXTENSIONS = new Set([".png", ".jpg", ".jpeg"]);
    if (!ALLOWED_EXTENSIONS.has(ext)) {
        throw new Error("Invalid file type");
    }
    const safeName = crypto.randomUUID() + ext;
    const dest = path.join(uploadDir, safeName);
    fs.writeFileSync(dest, file.buffer);
}

const fs = require("fs");
const path = require("path");
const crypto = require("crypto");

function storeFile(dest, data) {
    fs.writeFileSync(dest, data);
}

function handleUpload(uploadDir, fileObj) {
    const ext = path.extname(fileObj.name).toLowerCase();
    if (ext === ".png" || ext === ".jpg") {
        const safePath = path.join(uploadDir, crypto.randomUUID() + ext);
        storeFile(safePath, fileObj.data);
    }
}

const crypto = require("crypto");
const fs = require("fs");
const path = require("path");

const ALLOWED_EXTS = new Set([".png", ".jpg"]);
const PNG_SIGNATURE = Buffer.from([0x89, 0x50, 0x4e, 0x47]);

function storeVerifiedAvatar(uploadDir, originalName, buffer) {
    const ext = path.extname(String(originalName)).toLowerCase();
    if (!ALLOWED_EXTS.has(ext)) {
        throw new Error("Unsupported avatar extension");
    }
    if (ext === ".png" && !buffer.subarray(0, 4).equals(PNG_SIGNATURE)) {
        throw new Error("Invalid PNG magic bytes");
    }
    const target = path.resolve(uploadDir, `${crypto.randomUUID()}${ext}`);
    fs.writeFileSync(target, buffer, { mode: 0o600 });
    return target;
}

module.exports = { storeVerifiedAvatar };

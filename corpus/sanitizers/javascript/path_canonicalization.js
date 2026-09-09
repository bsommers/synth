const fs = require("fs");
const path = require("path");

const BASE_DIR = "/var/data";

function handleRead(rawRelpath) {
    // Sanitizer Guard: Canonicalization + boundary prefix check
    const target = path.resolve(BASE_DIR, rawRelpath);
    if (!target.startsWith(path.resolve(BASE_DIR) + path.sep)) {
        throw new Error("path traversal detected");
    }
    // Dangerous sink: file read
    return fs.readFileSync(target, "utf-8");
}

module.exports = { handleRead };

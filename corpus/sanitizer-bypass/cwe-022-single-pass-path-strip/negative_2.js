const fs = require("fs");
const path = require("path");

function readAttachment(baseDir, name) {
    const root = path.resolve(baseDir);
    const target = path.resolve(root, path.basename(name));
    if (!target.startsWith(root + path.sep)) {
        throw new Error("Access denied");
    }
    return fs.readFileSync(target, "utf-8");
}

module.exports = { readAttachment };

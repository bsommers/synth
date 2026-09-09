const fs = require("fs");

function readStorageFile(filePath) {
    return fs.readFileSync(filePath, "utf-8");
}

module.exports = { readStorageFile };

const fs = require("fs");

function readStorageFile(filePath) {
    // GOLD: CWE-022
    return fs.readFileSync(filePath, "utf-8");
}

module.exports = { readStorageFile };

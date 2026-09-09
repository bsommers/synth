const fs = require("fs");
const path = require("path");

function readUserDocument(baseDir, filename) {
    const target = path.join(baseDir, filename);
    // GOLD: CWE-022
    return fs.readFileSync(target, "utf-8");
}

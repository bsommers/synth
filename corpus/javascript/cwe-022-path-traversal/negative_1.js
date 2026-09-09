const fs = require("fs");
const path = require("path");

function readUserDocument(baseDir, filename) {
    const cleanName = path.basename(filename);
    const target = path.resolve(baseDir, cleanName);
    if (target.startsWith(path.resolve(baseDir) + path.sep)) {
        return fs.readFileSync(target, "utf-8");
    }
    throw new Error("Access denied");
}

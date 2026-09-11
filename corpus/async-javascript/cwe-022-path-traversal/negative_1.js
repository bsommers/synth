const fs = require("fs").promises;
const path = require("path");

async function readUserFile(baseDir, filename) {
    const safeName = path.basename(filename);
    const filePath = path.resolve(baseDir, safeName);
    if (!filePath.startsWith(path.resolve(baseDir))) {
        throw new Error("Access denied");
    }
    return await fs.readFile(filePath, "utf-8");
}

module.exports = { readUserFile };

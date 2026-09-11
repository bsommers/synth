const fs = require("fs").promises;
const path = require("path");

async function readUserFile(baseDir, filename) {
    const filePath = path.join(baseDir, filename);
    // GOLD: CWE-022
    return await fs.readFile(filePath, "utf-8");
}

module.exports = { readUserFile };

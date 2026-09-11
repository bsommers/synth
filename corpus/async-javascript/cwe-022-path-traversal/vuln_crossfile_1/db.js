const fs = require("fs").promises;

async function readFileFromDisk(targetPath) {
    // GOLD: CWE-022
    return await fs.readFile(targetPath, "utf-8");
}

module.exports = { readFileFromDisk };

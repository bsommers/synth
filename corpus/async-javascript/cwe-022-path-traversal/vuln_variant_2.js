const fs = require("fs").promises;
const path = require("path");

async function readMultipleUserFiles(baseDir, filenames) {
    const reads = filenames.map(async (name) => {
        const full = path.resolve(baseDir, name);
        // GOLD: CWE-022
        return await fs.readFile(full, "utf-8");
    });
    return await Promise.all(reads);
}

module.exports = { readMultipleUserFiles };

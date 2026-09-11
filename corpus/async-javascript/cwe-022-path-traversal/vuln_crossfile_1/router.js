const path = require("path");
const { readFileFromDisk } = require("./db");

// SOURCE: CWE-022
async function serveAttachment(baseDir, userInput) {
    const fullPath = path.join(baseDir, userInput);
    return await readFileFromDisk(fullPath);
}

module.exports = { serveAttachment };

const fs = require("fs").promises;
const path = require("path");

async function loadFileContent(filePath) {
    return await fs.readFile(filePath, "utf-8");
}

async function handleFileRequest(baseDir, requestedPath) {
    const safeName = path.basename(requestedPath);
    const target = path.join(baseDir, safeName);
    return await loadFileContent(target);
}

module.exports = { loadFileContent, handleFileRequest };

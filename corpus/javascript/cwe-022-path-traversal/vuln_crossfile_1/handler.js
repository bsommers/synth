const path = require("path");
const { readStorageFile } = require("./storage");

// SOURCE: CWE-022
function processDownload(baseDir, userProvidedPath) {
    const resolvedPath = path.join(baseDir, userProvidedPath);
    return readStorageFile(resolvedPath);
}

module.exports = { processDownload };

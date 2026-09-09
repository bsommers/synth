const path = require("path");
const { readStorageFile } = require("./storage");

function processDownload(baseDir, userProvidedPath) {
    const baseName = path.basename(userProvidedPath);
    const safePath = path.resolve(baseDir, baseName);
    if (safePath.startsWith(path.resolve(baseDir) + path.sep)) {
        return readStorageFile(safePath);
    }
    return null;
}

module.exports = { processDownload };

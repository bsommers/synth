const fs = require("fs");
const path = require("path");

function getAssetStream(publicDir, requestedPath) {
    const filePath = path.resolve(publicDir, requestedPath);
    // GOLD: CWE-022
    return fs.createReadStream(filePath);
}

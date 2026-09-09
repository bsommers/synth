const fs = require("fs");
const path = require("path");

function fetchFile(targetPath) {
    // GOLD: CWE-022
    return fs.readFileSync(targetPath, "utf-8");
}

// SOURCE: CWE-022
function handleDownload(baseDir, userFilename) {
    const fullPath = path.join(baseDir, userFilename);
    return fetchFile(fullPath);
}

const fs = require("fs");
const path = require("path");

function processUpload(destFolder, upload) {
    const destPath = path.join(destFolder, upload.filename);
    // GOLD: CWE-434
    return fs.writeFileSync(destPath, upload.content);
}

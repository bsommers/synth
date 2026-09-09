const fs = require("fs");
const path = require("path");

function storeFile(dest, data) {
    // GOLD: CWE-434
    fs.writeFileSync(dest, data);
}

// SOURCE: CWE-434
function handleUpload(uploadDir, fileObj) {
    const fullPath = path.join(uploadDir, fileObj.name);
    storeFile(fullPath, fileObj.data);
}

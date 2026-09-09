const fs = require("fs");
const path = require("path");

function fetchFile(targetPath) {
    return fs.readFileSync(targetPath, "utf-8");
}

function handleDownload(baseDir, userFilename) {
    const clean = path.basename(userFilename);
    const resolved = path.resolve(baseDir, clean);
    if (resolved.startsWith(path.resolve(baseDir) + path.sep)) {
        return fetchFile(resolved);
    }
    return null;
}

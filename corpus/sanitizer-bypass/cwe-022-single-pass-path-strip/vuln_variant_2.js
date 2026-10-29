const fs = require("fs");

function readAttachment(baseDir, name) {
    const cleaned = name.replace("../", "");
    const target = baseDir + "/" + cleaned;
    // GOLD: CWE-022
    return fs.readFileSync(target, "utf-8");
}

module.exports = { readAttachment };

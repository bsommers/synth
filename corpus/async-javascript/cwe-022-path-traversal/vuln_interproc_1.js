const { EventEmitter } = require("events");
const fs = require("fs").promises;
const path = require("path");

async function loadFileContent(filePath) {
    // GOLD: CWE-022
    return await fs.readFile(filePath, "utf-8");
}

// SOURCE: CWE-022
async function handleFileRequest(baseDir, requestedPath) {
    const bus = new EventEmitter();
    let content = null;
    bus.on("read", async (p) => {
        content = await loadFileContent(p);
    });
    const target = path.join(baseDir, requestedPath);
    bus.emit("read", target);
    return content;
}

module.exports = { loadFileContent, handleFileRequest };

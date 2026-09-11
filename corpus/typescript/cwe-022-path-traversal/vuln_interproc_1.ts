import * as fs from "fs";
import * as path from "path";

function loadFromDisk(targetPath: string): Buffer {
    // GOLD: CWE-022
    return fs.readFileSync(targetPath);
}

export function handleFileRequest(userFile: string): Buffer {
    // SOURCE: CWE-022
    const fullPath = path.join("/base/dir", userFile);
    return loadFromDisk(fullPath);
}

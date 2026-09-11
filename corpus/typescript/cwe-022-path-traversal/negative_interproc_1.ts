import * as fs from "fs";
import * as path from "path";

function loadFromDisk(targetPath: string): Buffer {
    return fs.readFileSync(targetPath);
}

export function handleFileRequestSafe(userFile: string): Buffer {
    const baseDir = "/base/dir";
    const safePath = path.resolve(baseDir, path.basename(userFile));
    return loadFromDisk(safePath);
}

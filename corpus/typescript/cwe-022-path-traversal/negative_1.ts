import * as fs from "fs";
import * as path from "path";

export function readFileFromStoreSafe(userPath: string): Buffer {
    const root = "/var/storage";
    const resolved = path.resolve(root, userPath);
    if (!resolved.startsWith(root + path.sep)) {
        throw new Error("Invalid path");
    }
    return fs.readFileSync(resolved);
}

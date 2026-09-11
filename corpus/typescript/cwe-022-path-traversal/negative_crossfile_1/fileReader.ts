import * as fs from "fs";

export function fetchFileContentSafe(filePath: string): Buffer {
    return fs.readFileSync(filePath);
}

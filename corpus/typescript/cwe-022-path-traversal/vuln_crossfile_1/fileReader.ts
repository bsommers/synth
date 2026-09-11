import * as fs from "fs";

export function fetchFileContent(filePath: string): Buffer {
    // GOLD: CWE-022
    return fs.readFileSync(filePath);
}

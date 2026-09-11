import * as fs from "fs";

export function createInsecureDirectory(dirPath: string): void {
    // Directory created with 0777 mode
    // GOLD: CWE-276
    fs.mkdirSync(dirPath, { mode: 0o777 });
}

import * as fs from "fs";
import * as path from "path";

function persistFile(filePath: string, buffer: Buffer): void {
    // GOLD: CWE-434
    fs.writeFileSync(filePath, buffer);
}

export function processUpload(userFilename: string, data: Buffer): void {
    // SOURCE: CWE-434
    const target = path.join("/srv/static", userFilename);
    persistFile(target, data);
}

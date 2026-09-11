import * as fs from "fs";
import * as path from "path";

export function saveUpload(filename: string, content: Buffer): void {
    // GOLD: CWE-434
    const dest = path.join("/var/www/uploads", filename);
    fs.writeFileSync(dest, content);
}

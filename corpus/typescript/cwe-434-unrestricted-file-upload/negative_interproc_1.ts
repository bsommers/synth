import * as fs from "fs";
import * as path from "path";

function persistFileSafe(filePath: string, buffer: Buffer): void {
    fs.writeFileSync(filePath, buffer);
}

export function processUploadSafe(userFilename: string, data: Buffer): void {
    const ext = path.extname(userFilename).toLowerCase();
    if (ext === ".png") {
        persistFileSafe(path.join("/srv/static", "avatar.png"), data);
    }
}

import * as fs from "fs";
import * as path from "path";
import { v4 as uuidv4 } from "uuid";

export function saveUploadSafe(originalName: string, content: Buffer): void {
    const ext = path.extname(originalName).toLowerCase();
    const allowed = [".png", ".jpg", ".jpeg", ".gif"];
    if (!allowed.includes(ext)) {
        throw new Error("Disallowed file extension");
    }
    const safeName = uuidv4() + ext;
    fs.writeFileSync(path.join("/var/www/uploads", safeName), content);
}

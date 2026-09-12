import * as fs from "fs";
import * as path from "path";
import * as crypto from "crypto";

export function saveUploadSafe(originalName: string, content: Buffer): void {
    const ext = path.extname(originalName).toLowerCase();
    const allowed = [".png", ".jpg", ".jpeg", ".gif"];
    if (!allowed.includes(ext)) {
        throw new Error("Disallowed file extension");
    }
    const safeName = crypto.randomUUID() + ext;
    fs.writeFileSync(path.join("/var/www/uploads", safeName), content);
}

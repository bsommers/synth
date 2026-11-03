import * as crypto from "crypto";
import * as fs from "fs";
import * as path from "path";

const ALLOWED_EXTENSIONS = new Set([".png", ".jpg"]);
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47]);

export function saveVerifiedImage(uploadDir: string, originalName: string, content: Buffer): string {
    const ext = path.extname(originalName).toLowerCase();
    if (!ALLOWED_EXTENSIONS.has(ext)) {
        throw new Error("Disallowed image extension");
    }
    if (ext === ".png" && !content.subarray(0, 4).equals(PNG_MAGIC)) {
        throw new Error("Invalid PNG magic bytes");
    }
    const safeFilename = `${crypto.randomUUID()}${ext}`;
    const dest = path.resolve(uploadDir, safeFilename);
    fs.writeFileSync(dest, content, { mode: 0o600 });
    return dest;
}

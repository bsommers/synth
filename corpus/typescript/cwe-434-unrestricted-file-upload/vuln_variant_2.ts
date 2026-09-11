import * as fs from "fs";

export function handleAvatarUpload(clientName: string, fileBuffer: Buffer): void {
    // GOLD: CWE-434
    fs.writeFileSync("/public/avatars/" + clientName, fileBuffer);
}

import * as fs from "fs";

export function createSecureFile(filePath: string, data: string): void {
    // Owner read/write only (0600)
    fs.writeFileSync(filePath, data, { mode: 0o600 });
}

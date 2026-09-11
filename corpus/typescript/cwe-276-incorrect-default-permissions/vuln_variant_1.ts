import * as fs from "fs";

export function createWorldWritableFile(filePath: string, data: string): void {
    // World readable/writable permissions
    // GOLD: CWE-276
    fs.writeFileSync(filePath, data, { mode: 0o777 });
}

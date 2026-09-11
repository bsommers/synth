import * as fs from "fs";
import * as path from "path";

export function readFileFromStore(userPath: string): Buffer {
    // GOLD: CWE-022
    return fs.readFileSync(path.join("/var/storage", userPath));
}

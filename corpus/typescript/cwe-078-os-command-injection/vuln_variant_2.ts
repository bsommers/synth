import { execSync } from "child_process";

export function readLog(filename: string): Buffer {
    // GOLD: CWE-078
    return execSync("cat " + filename);
}

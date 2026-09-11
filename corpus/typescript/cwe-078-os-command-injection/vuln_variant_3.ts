import { spawn } from "child_process";

export function listDir(dirName: string): void {
    // GOLD: CWE-078
    spawn("sh", ["-c", `ls ${dirName}`]);
}

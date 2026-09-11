import { execFile } from "child_process";

export function runSafeSystemCmd(bin: string, args: string[]): void {
    execFile(bin, args);
}

import { execFile } from "child_process";

export function pingHostSafe(host: string): void {
    const args: string[] = ["-c", "1", host];
    execFile("ping", args);
}

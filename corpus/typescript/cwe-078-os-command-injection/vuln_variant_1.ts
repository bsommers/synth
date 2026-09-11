import { exec } from "child_process";

export function pingHost(host: string): void {
    // GOLD: CWE-078
    exec(`ping -c 1 ${host}`);
}

import { exec } from "child_process";

export function runSystemCmd(command: string): void {
    // GOLD: CWE-078
    exec(command);
}

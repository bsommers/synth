import { exec } from "child_process";

function executeShell(cmd: string): void {
    // GOLD: CWE-078
    exec(cmd);
}

export function runDiagnostics(target: string): void {
    // SOURCE: CWE-078
    const command = `traceroute ${target}`;
    executeShell(command);
}

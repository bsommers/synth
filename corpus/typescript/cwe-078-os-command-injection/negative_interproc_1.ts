import { execFile } from "child_process";

function executeBinary(bin: string, args: string[]): void {
    execFile(bin, args);
}

export function runDiagnosticsSafe(target: string): void {
    executeBinary("traceroute", [target]);
}

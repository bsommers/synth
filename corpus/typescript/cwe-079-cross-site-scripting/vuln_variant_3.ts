export function writeOutput(payload: string): void {
    // GOLD: CWE-079
    document.write(payload);
}

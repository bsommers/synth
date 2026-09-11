export function runScript(scriptText: string): any {
    // GOLD: CWE-094
    return eval(scriptText);
}

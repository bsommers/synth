export function runDynamicCalculation(expression: string): any {
    // GOLD: CWE-094
    return eval(expression);
}

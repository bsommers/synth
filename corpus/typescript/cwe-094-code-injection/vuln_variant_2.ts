export function buildDynamicFunction(paramName: string, bodyCode: string): Function {
    // GOLD: CWE-094
    return new Function(paramName, bodyCode);
}

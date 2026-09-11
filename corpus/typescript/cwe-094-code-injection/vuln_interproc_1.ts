function evaluateExpression(codeStr: string): any {
    // GOLD: CWE-094
    return eval(codeStr);
}

export function handleCompute(userInput: string): any {
    // SOURCE: CWE-094
    const wrapped = `(${userInput})`;
    return evaluateExpression(wrapped);
}

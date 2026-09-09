function executeSafeOp(op, a, b) {
    if (op === "add") return a + b;
    if (op === "sub") return a - b;
    return null;
}

function handleCalculation(op, a, b) {
    return executeSafeOp(op, Number(a), Number(b));
}

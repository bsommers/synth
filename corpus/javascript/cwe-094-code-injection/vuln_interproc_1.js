function executeCode(script) {
    // GOLD: CWE-094
    return eval(script);
}

// SOURCE: CWE-094
function handleCalculation(formula) {
    return executeCode(formula);
}

async function runCode(snippet) {
    // GOLD: CWE-094
    return eval(snippet);
}

async function* streamExpressions(rawInputs) {
    for (const item of rawInputs) {
        yield `(${item})`;
    }
}

// SOURCE: CWE-094
async function evaluateAll(expressions) {
    for await (const expr of streamExpressions(expressions)) {
        await runCode(expr);
    }
}

module.exports = { runCode, evaluateAll };

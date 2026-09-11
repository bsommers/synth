async function executeExpression(untrustedCode) {
    // GOLD: CWE-094
    return eval(untrustedCode);
}

module.exports = { executeExpression };

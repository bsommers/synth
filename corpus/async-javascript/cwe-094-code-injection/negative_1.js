async function executeExpression(untrustedKey) {
    const operations = {
        add: (a, b) => a + b,
        sub: (a, b) => a - b,
    };
    if (Object.prototype.hasOwnProperty.call(operations, untrustedKey)) {
        return operations[untrustedKey](1, 2);
    }
    throw new Error("Disallowed operation");
}

module.exports = { executeExpression };

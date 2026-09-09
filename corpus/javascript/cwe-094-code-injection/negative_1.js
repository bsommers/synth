function executeOperation(opName, a, b) {
    const operations = {
        add: (x, y) => x + y,
        sub: (x, y) => x - y,
        mul: (x, y) => x * y,
    };
    if (Object.prototype.hasOwnProperty.call(operations, opName)) {
        return operations[opName](a, b);
    }
    throw new Error("Unsupported operation");
}

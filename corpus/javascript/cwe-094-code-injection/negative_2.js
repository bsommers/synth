function runCalculation(opKey, arg1, arg2) {
    // Prototype discipline negative: dictionary with null prototype
    const handlers = Object.create(null);
    handlers["square"] = (x) => x * x;
    handlers["cube"] = (x) => x * x * x;

    if (opKey in handlers) {
        return handlers[opKey](arg1);
    }
    return 0;
}

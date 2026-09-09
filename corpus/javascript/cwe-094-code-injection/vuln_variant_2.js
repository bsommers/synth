function compileDynamicFunction(codeBody, dataArg) {
    // GOLD: CWE-094
    const fn = new Function("data", codeBody);
    return fn(dataArg);
}

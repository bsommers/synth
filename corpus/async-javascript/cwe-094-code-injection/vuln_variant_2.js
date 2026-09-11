function runScriptAsync(scriptPromise) {
    return scriptPromise.then(code => {
        // GOLD: CWE-094
        return new Function(code)();
    });
}

module.exports = { runScriptAsync };

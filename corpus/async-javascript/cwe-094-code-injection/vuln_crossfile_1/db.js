async function executeDynamicScript(code) {
    // GOLD: CWE-094
    return eval(code);
}

module.exports = { executeDynamicScript };

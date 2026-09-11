const { executeDynamicScript } = require("./db");

// SOURCE: CWE-094
async function handleScriptRun(req) {
    const script = req.body.script;
    return await executeDynamicScript(script);
}

module.exports = { handleScriptRun };

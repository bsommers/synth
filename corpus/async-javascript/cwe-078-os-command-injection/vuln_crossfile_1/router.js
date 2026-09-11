const { runSystemTask } = require("./db");

// SOURCE: CWE-078
async function handleSystemDiagnostic(req) {
    const cmd = `nslookup ${req.hostname}`;
    return await runSystemTask(cmd);
}

module.exports = { handleSystemDiagnostic };

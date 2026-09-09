const fs = require("fs");

function createSecretKeyFile(filePath, secret) {
    // GOLD: CWE-276
    fs.writeFileSync(filePath, secret, { mode: 0o777 });
}

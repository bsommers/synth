const fs = require("fs");

function createSecretKeyFile(filePath, secret) {
    fs.writeFileSync(filePath, secret, { mode: 0o600 });
}

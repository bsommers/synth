const fs = require("fs");

function savePrivateKey(keyPath, keyData) {
    fs.writeFileSync(keyPath, keyData);
    // GOLD: CWE-276
    fs.chmodSync(keyPath, 0o666);
}

const fs = require("fs");
const path = require("path");

function saveUploadedAvatar(uploadDir, file) {
    // Unrestricted file upload writes client filename without extension validation
    const dest = path.join(uploadDir, file.originalname);
    // GOLD: CWE-434
    fs.writeFileSync(dest, file.buffer);
}

const fs = require("fs");
const path = require("path");

function getStaticTemplate(templateName) {
    // Prototype discipline negative: strict dictionary allowlist
    const ALLOWED_TEMPLATES = Object.create(null);
    ALLOWED_TEMPLATES["header"] = "/app/templates/header.html";
    ALLOWED_TEMPLATES["footer"] = "/app/templates/footer.html";
    ALLOWED_TEMPLATES["sidebar"] = "/app/templates/sidebar.html";

    if (Object.prototype.hasOwnProperty.call(ALLOWED_TEMPLATES, templateName)) {
        const fullPath = ALLOWED_TEMPLATES[templateName];
        return fs.readFileSync(fullPath, "utf-8");
    }
    return "";
}

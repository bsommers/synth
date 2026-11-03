const https = require("https");
const { URL } = require("url");

const ALLOWED_HOSTS = new Set(["api.example.com", "cdn.example.org"]);

function fetchPartnerHealth(rawUrl, callback) {
    const parsed = new URL(rawUrl);
    if (parsed.protocol !== "https:" || !ALLOWED_HOSTS.has(parsed.hostname)) {
        throw new Error("Blocked outbound request to untrusted host");
    }
    if (parsed.port !== "" && parsed.port !== "443") {
        throw new Error("Blocked non-standard outbound port");
    }
    const safeUrl = new URL(parsed.pathname, `https://${parsed.hostname}`);
    return https.get(safeUrl.toString(), callback);
}

module.exports = { fetchPartnerHealth };

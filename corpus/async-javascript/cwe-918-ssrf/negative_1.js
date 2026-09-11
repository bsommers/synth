const http = require("http");

const ALLOWED_HOSTS = new Set(["api.internal.local", "service.internal.local"]);

async function fetchUrl(targetUrl) {
    const parsed = new URL(targetUrl);
    if (!ALLOWED_HOSTS.has(parsed.hostname)) {
        throw new Error("Forbidden host");
    }
    return http.get(targetUrl);
}

module.exports = { fetchUrl };

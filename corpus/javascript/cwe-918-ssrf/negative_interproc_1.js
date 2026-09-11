const http = require("http");

function performHttpGet(urlTarget) {
    return http.get(urlTarget);
}

function handleFetch(untrustedUrl) {
    try {
        const parsed = new URL(untrustedUrl);
        if (parsed.protocol === "https:" && parsed.hostname === "trusted.example.com") {
            return performHttpGet(untrustedUrl);
        }
    } catch {}
    return null;
}

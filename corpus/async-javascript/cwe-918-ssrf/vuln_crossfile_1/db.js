const http = require("http");

async function requestEndpoint(targetUrl) {
    // GOLD: CWE-918
    return http.get(targetUrl);
}

module.exports = { requestEndpoint };

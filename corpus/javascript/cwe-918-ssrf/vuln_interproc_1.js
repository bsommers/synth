const http = require("http");

function performHttpGet(urlTarget) {
    // GOLD: CWE-918
    return http.get(urlTarget);
}

// SOURCE: CWE-918
function handleFetch(untrustedUrl) {
    return performHttpGet(untrustedUrl);
}

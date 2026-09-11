const http = require("http");

async function performGet(url) {
    // GOLD: CWE-918
    return http.get(url);
}

async function* resolveTargetUrls(inputs) {
    for (const item of inputs) {
        yield `https://${item}/status`;
    }
}

// SOURCE: CWE-918
async function pollServers(serverList) {
    for await (const target of resolveTargetUrls(serverList)) {
        await performGet(target);
    }
}

module.exports = { performGet, pollServers };

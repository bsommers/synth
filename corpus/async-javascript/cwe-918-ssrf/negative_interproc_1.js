const http = require("http");

async function performGet(url) {
    return http.get(url);
}

async function pollServers(serverIds) {
    for (const id of serverIds) {
        const safeId = parseInt(id, 10);
        if (!isNaN(safeId)) {
            await performGet(`https://status.internal.local/nodes/${safeId}`);
        }
    }
}

module.exports = { performGet, pollServers };

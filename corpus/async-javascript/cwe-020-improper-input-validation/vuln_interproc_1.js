const net = require("net");

async function connectToService(targetPort) {
    // GOLD: CWE-020
    return net.connect({ port: targetPort, host: "127.0.0.1" });
}

// SOURCE: CWE-020
async function routeConnection(untrustedPort) {
    const port = parseInt(untrustedPort, 10);
    return await connectToService(port);
}

module.exports = { connectToService, routeConnection };

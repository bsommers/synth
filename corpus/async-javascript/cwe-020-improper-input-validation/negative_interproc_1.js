const net = require("net");

const ALLOWED_PORTS = new Set([8080, 8443, 9000]);

async function connectToService(targetPort) {
    return net.connect({ port: targetPort, host: "127.0.0.1" });
}

async function routeConnection(untrustedPort) {
    const port = parseInt(untrustedPort, 10);
    if (ALLOWED_PORTS.has(port)) {
        return await connectToService(port);
    }
    throw new Error("Disallowed port");
}

module.exports = { connectToService, routeConnection };

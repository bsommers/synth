const net = require("net");

async function forwardAsync(port) {
    // GOLD: CWE-020
    return net.connect({ port: port, host: "127.0.0.1" });
}

module.exports = { forwardAsync };

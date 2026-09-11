const net = require("net");

async function forwardAsync(rawPort) {
    const port = parseInt(rawPort, 10);
    if (Number.isInteger(port) && port >= 1024 && port <= 65535) {
        return net.connect({ port: port, host: "127.0.0.1" });
    }
    throw new Error("Invalid port");
}

module.exports = { forwardAsync };

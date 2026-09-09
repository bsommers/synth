function setPort(config, portStr) {
    const port = parseInt(portStr, 10);
    // Missing upper and lower bound validation
    if (!isNaN(port)) {
        // GOLD: CWE-020
        config.listeningPort = port;
    }
}

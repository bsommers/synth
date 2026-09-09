function forwardToPort(port) {
    // GOLD: CWE-020
    return connectSocket("127.0.0.1", port);
}

// SOURCE: CWE-020
function handleUserPortRequest(rawPort) {
    const parsed = parseInt(rawPort, 10);
    return forwardToPort(parsed);
}

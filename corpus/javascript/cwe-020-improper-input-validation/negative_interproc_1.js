function forwardToPort(port) {
    return connectSocket("127.0.0.1", port);
}

function validateAndForward(rawPort) {
    const parsed = parseInt(rawPort, 10);
    if (!isNaN(parsed) && parsed >= 1024 && parsed <= 65535) {
        return forwardToPort(parsed);
    }
    return null;
}

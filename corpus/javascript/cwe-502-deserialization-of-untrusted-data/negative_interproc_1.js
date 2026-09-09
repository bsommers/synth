function deserializePayload(raw) {
    return JSON.parse(raw);
}

function parseSessionState(cookieValue) {
    try {
        return deserializePayload(cookieValue);
    } catch {
        return null;
    }
}

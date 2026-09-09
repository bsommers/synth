function loadUserSession(rawCookie) {
    try {
        return JSON.parse(rawCookie);
    } catch {
        return null;
    }
}

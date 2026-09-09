function validateRedirect(targetUrl) {
    try {
        const parsed = new URL(targetUrl);
        if (parsed.protocol === "https:" && parsed.hostname === "example.com") {
            return targetUrl;
        }
    } catch {
        // invalid URL
    }
    return "/";
}

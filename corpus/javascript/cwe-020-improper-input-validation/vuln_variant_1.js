function validateRedirect(targetUrl) {
    // Improper unanchored regex allows attacker-domain.com.evil.com
    const trustedPattern = /https:\/\/example\.com/;
    if (trustedPattern.test(targetUrl)) {
        // GOLD: CWE-020
        return processRedirect(targetUrl);
    }
    return "/";
}

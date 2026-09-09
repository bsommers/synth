const axios = require("axios");

function fetchRemoteWebhook(targetUrl) {
    try {
        const parsed = new URL(targetUrl);
        const ALLOWED_HOSTS = new Set(["api.partner.com", "webhooks.service.com"]);
        if (parsed.protocol === "https:" && ALLOWED_HOSTS.has(parsed.hostname)) {
            return axios.get(targetUrl);
        }
    } catch {
        // invalid URL
    }
    throw new Error("Disallowed webhook host");
}

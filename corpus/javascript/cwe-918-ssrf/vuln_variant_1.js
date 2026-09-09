const axios = require("axios");

function fetchRemoteWebhook(targetUrl) {
    // GOLD: CWE-918
    return axios.get(targetUrl);
}

const { requestEndpoint } = require("./db");

// SOURCE: CWE-918
async function handleWebhook(req) {
    const webhookUrl = req.body.url;
    return await requestEndpoint(webhookUrl);
}

module.exports = { handleWebhook };

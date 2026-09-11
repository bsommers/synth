// GOLD: CWE-798
const API_SECRET_KEY = "sk_live_51Hxxxxxxxxxxxxxxxxxxxxxxxxx";

function getClient() {
    return new ExternalApiClient(API_SECRET_KEY);
}

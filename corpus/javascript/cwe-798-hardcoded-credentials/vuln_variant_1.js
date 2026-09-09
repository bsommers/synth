// GOLD: CWE-798
const API_SECRET_KEY = "sk_live_994829384729184729384729184729";

function getClient() {
    return new ExternalApiClient(API_SECRET_KEY);
}

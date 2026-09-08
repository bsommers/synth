#include <string>

struct HttpClient {
    void get(const std::string& url);
};

void fetch_webhook(HttpClient& client, const std::string& webhook_url) {
    // Unvalidated target URL allowing access to internal metadata endpoints
    // GOLD: CWE-918
    client.get(webhook_url);
}

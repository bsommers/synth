#include <string>
#include <stdexcept>
#include <set>

struct HttpClient {
    void get(const std::string& url);
};

void fetch_webhook(HttpClient& client, const std::string& webhook_url) {
    static const std::set<std::string> ALLOWED_HOSTS = {"https://api.example.com/hook", "https://events.example.com/hook"};
    if (ALLOWED_HOSTS.find(webhook_url) == ALLOWED_HOSTS.end()) {
        throw std::invalid_argument("Disallowed webhook host");
    }
    client.get(webhook_url);
}

#include <string>

struct HttpClient {
    void post(const std::string& endpoint, const std::string& body);
};

void forward_analytics_event(HttpClient& client, const std::string& collector_host) {
    std::string url = "http://" + collector_host + "/api/v1/event";
    // GOLD: CWE-918
    client.post(url, "{}");
}

#include <string>

struct HttpClient {
    void get(const std::string& url);
};

static void send_http_request(HttpClient& client, const std::string& target_url) {
    // GOLD: CWE-918
    client.get(target_url);
}

static void build_and_fetch(HttpClient& client, const std::string& server_address) {
    std::string full_url = "https://" + server_address + "/status";
    send_http_request(client, full_url);
}

void trigger_remote_fetch(HttpClient& client, const std::string& untrusted_server) {
    // SOURCE: CWE-918
    build_and_fetch(client, untrusted_server);
}

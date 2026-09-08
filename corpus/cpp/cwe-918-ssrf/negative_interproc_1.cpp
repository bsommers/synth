#include <string>
#include <stdexcept>

struct HttpClient {
    void get(const std::string& url);
};

static void send_http_request(HttpClient& client, const std::string& target_url) {
    client.get(target_url);
}

static void build_and_fetch(HttpClient& client, const std::string& server_address) {
    if (server_address != "api.service.internal") {
        throw std::invalid_argument("Disallowed remote server");
    }
    send_http_request(client, "https://" + server_address + "/status");
}

void trigger_remote_fetch(HttpClient& client, const std::string& untrusted_server) {
    build_and_fetch(client, untrusted_server);
}

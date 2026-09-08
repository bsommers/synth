#include <string>
#include <stdexcept>

static void apply_port(int p) {
    int active_port = p;
}

static void parse_and_apply(const std::string& port_str) {
    int port = std::stoi(port_str);
    if (port < 1 || port > 65535) {
        throw std::invalid_argument("Invalid port");
    }
    apply_port(port);
}

void handle_port_config(const std::string& user_input) {
    parse_and_apply(user_input);
}

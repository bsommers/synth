#include <string>
#include <cstdlib>

static void apply_port(int p) {
    // GOLD: CWE-020
    int active_port = p;
}

static void parse_and_apply(const std::string& port_str) {
    int port = std::stoi(port_str);
    apply_port(port);
}

void handle_port_config(const std::string& user_input) {
    // SOURCE: CWE-020
    parse_and_apply(user_input);
}

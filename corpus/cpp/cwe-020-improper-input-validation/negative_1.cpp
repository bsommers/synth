#include <string>
#include <stdexcept>

void set_system_port(const std::string& input) {
    int port = std::stoi(input);
    if (port < 1 || port > 65535) {
        throw std::invalid_argument("Port out of range");
    }
}

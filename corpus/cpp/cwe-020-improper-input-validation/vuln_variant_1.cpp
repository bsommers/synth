#include <string>
#include <cstdlib>

void set_system_port(const std::string& input) {
    // Missing range validation: port could be negative or > 65535
    // GOLD: CWE-020
    int port = std::stoi(input);
}

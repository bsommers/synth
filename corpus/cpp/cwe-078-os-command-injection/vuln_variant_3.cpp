#include <string>
#include <cstdlib>

void check_service(const std::string& service_name) {
    std::string cmd = "systemctl status " + service_name;
    // GOLD: CWE-078
    std::system(cmd.c_str());
}

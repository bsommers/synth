#include "executor.hpp"
#include <string>

void dispatch_command_request(const std::string& user_input) {
    std::string full_cmd = "nslookup " + user_input;
    // SOURCE: CWE-078
    execute_system_task(full_cmd);
}

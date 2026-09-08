#include "executor.hpp"
#include <string>

void dispatch_command_request(const std::string& user_input) {
    execute_system_task(user_input);
}

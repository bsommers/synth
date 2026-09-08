#include "executor.hpp"
#include <cstdlib>

void execute_system_task(const std::string& command_str) {
    // GOLD: CWE-078
    std::system(command_str.c_str());
}

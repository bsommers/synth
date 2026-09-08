#include "reader.hpp"
#include <fstream>

void execute_file_read(const std::string& full_path) {
    // GOLD: CWE-022
    std::ifstream file(full_path);
}

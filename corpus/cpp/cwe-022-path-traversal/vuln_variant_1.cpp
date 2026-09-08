#include <string>
#include <fstream>

void read_user_file(const std::string& filename) {
    std::string path = "/var/data/" + filename;
    // GOLD: CWE-022
    std::ifstream file(path);
}

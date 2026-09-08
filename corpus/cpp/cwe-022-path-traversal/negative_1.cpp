#include <string>
#include <filesystem>
#include <fstream>
#include <stdexcept>

namespace fs = std::filesystem;

void read_user_file(const std::string& filename) {
    fs::path base = fs::canonical("/var/data");
    fs::path target = fs::weakly_canonical(base / filename);
    auto [root_end, nothing] = std::mismatch(base.begin(), base.end(), target.begin());
    if (root_end != base.end()) {
        throw std::runtime_error("Path traversal detected");
    }
    std::ifstream file(target);
}

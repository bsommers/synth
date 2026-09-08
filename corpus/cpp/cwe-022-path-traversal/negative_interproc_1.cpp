#include <string>
#include <filesystem>
#include <fstream>
#include <stdexcept>

namespace fs = std::filesystem;

static void open_file_sink(const fs::path& target) {
    std::ifstream stream(target);
}

static void build_and_open(const std::string& rel_path) {
    fs::path base = fs::canonical("/var/uploads");
    fs::path target = fs::weakly_canonical(base / rel_path);
    auto [root_end, nothing] = std::mismatch(base.begin(), base.end(), target.begin());
    if (root_end != base.end()) {
        throw std::runtime_error("Path traversal detected");
    }
    open_file_sink(target);
}

void process_file_request(const std::string& requested_filename) {
    build_and_open(requested_filename);
}

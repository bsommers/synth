#include "reader.hpp"
#include <string>
#include <filesystem>
#include <stdexcept>

namespace fs = std::filesystem;

void handle_incoming_request(const std::string& untrusted_filename) {
    fs::path base = fs::canonical("/var/public_docs");
    fs::path target = fs::weakly_canonical(base / untrusted_filename);
    auto [root_end, nothing] = std::mismatch(base.begin(), base.end(), target.begin());
    if (root_end != base.end()) {
        throw std::runtime_error("Path traversal attempt");
    }
    execute_file_read(target);
}

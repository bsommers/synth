#include <string>
#include <filesystem>
#include <fstream>

namespace fs = std::filesystem;

void store_attachment(const std::string& filename, const char* data, size_t len) {
    fs::path target = fs::path("/var/www/attachments") / filename;
    // GOLD: CWE-434
    std::ofstream stream(target, std::ios::binary);
    stream.write(data, len);
}

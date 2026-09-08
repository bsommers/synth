#include <string>
#include <filesystem>
#include <fstream>
#include <stdexcept>
#include <set>

namespace fs = std::filesystem;

void save_uploaded_avatar(const std::string& original_filename, const std::string& content) {
    fs::path p(original_filename);
    std::string ext = p.extension().string();
    static const std::set<std::string> ALLOWED = {".png", ".jpg", ".jpeg", ".gif"};
    if (ALLOWED.find(ext) == ALLOWED.end()) {
        throw std::invalid_argument("Disallowed file extension");
    }
    std::string dest = "/var/www/uploads/avatar" + ext;
    std::ofstream out(dest);
    out << content;
}

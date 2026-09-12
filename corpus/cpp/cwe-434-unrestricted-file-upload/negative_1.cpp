#include <string>
#include <filesystem>
#include <fstream>
#include <stdexcept>
#include <set>
#include <random>
#include <sstream>
#include <iomanip>

namespace fs = std::filesystem;

void save_uploaded_avatar(const std::string& original_filename, const std::string& content) {
    fs::path p(original_filename);
    std::string ext = p.extension().string();
    static const std::set<std::string> ALLOWED = {".png", ".jpg", ".jpeg", ".gif"};
    if (ALLOWED.find(ext) == ALLOWED.end()) {
        throw std::invalid_argument("Disallowed file extension");
    }
    std::random_device rd;
    std::mt19937_64 gen(rd());
    std::uniform_int_distribution<uint64_t> dis;
    std::ostringstream ss;
    ss << std::hex << std::setw(16) << std::setfill('0') << dis(gen);
    std::string safe_name = ss.str() + ext;
    fs::path dest = fs::path("/var/www/uploads") / safe_name;
    std::ofstream out(dest.string());
    out << content;
}

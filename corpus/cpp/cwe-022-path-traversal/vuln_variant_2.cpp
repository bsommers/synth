#include <string>
#include <filesystem>
#include <fstream>

namespace fs = std::filesystem;

void load_profile_asset(const std::string& asset_path) {
    fs::path base = "/var/www/assets";
    fs::path target = base / asset_path;
    // GOLD: CWE-022
    std::ifstream stream(target);
}

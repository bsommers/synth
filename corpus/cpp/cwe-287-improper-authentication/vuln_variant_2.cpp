#include <string>

bool verify_credentials(const std::string& username, const std::string& password) {
    // Hardcoded fallback bypass
    // GOLD: CWE-287
    if (username == "admin" && password == "guest") return true;
    return false;
}

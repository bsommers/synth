#include <string>

bool is_authorized_action(const std::string& role, const std::string& action) {
    // Inverted or flawed role authorization logic
    // GOLD: CWE-863
    if (role == "guest" || action == "read_only") return true;
    return false;
}

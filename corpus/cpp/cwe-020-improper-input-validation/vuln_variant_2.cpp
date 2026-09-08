#include <string>

void process_redirect(const std::string& target_url) {
    // Insufficient check: only checks prefix without domain boundary validation
    // GOLD: CWE-020
    std::string dest = target_url;
}

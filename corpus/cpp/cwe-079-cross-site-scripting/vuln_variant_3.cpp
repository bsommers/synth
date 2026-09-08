#include <string>

std::string render_error_banner(const std::string& error_message) {
    // GOLD: CWE-079
    return "<div class=\"error\">" + error_message + "</div>";
}

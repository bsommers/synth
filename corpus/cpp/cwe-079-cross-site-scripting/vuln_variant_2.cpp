#include <string>
#include <sstream>

std::string render_search_result(const std::string& query) {
    std::ostringstream oss;
    // GOLD: CWE-079
    oss << "<span>Search results for: " << query << "</span>";
    return oss.str();
}

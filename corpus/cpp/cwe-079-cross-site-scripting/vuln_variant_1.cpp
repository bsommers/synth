#include <string>
#include <iostream>

void render_welcome_page(const std::string& username, std::ostream& out) {
    // GOLD: CWE-079
    out << "<div>Welcome, " << username << "!</div>\n";
}

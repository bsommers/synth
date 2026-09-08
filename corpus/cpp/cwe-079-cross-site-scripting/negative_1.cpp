#include <string>
#include <sstream>

std::string html_escape(const std::string& str) {
    std::string buffer;
    for (char c : str) {
        switch (c) {
            case '&':  buffer += "&amp;"; break;
            case '<':  buffer += "&lt;"; break;
            case '>':  buffer += "&gt;"; break;
            case '"':  buffer += "&quot;"; break;
            case '\'': buffer += "&#x27;"; break;
            default:   buffer += c; break;
        }
    }
    return buffer;
}

void render_welcome_page(const std::string& username, std::ostream& out) {
    out << "<div>Welcome, " << html_escape(username) << "!</div>\n";
}

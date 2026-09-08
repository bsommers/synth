#include <string>
#include <ostream>

static std::string html_escape(const std::string& str) {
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

static void emit_html(std::ostream& out, const std::string& safe_content) {
    out << safe_content;
}

static void format_comment(std::ostream& out, const std::string& author, const std::string& text) {
    std::string safe_payload = "<p>" + html_escape(author) + ": " + html_escape(text) + "</p>";
    emit_html(out, safe_payload);
}

void render_user_comment(std::ostream& out, const std::string& author, const std::string& text) {
    format_comment(out, author, text);
}

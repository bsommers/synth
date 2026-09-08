#include <string>
#include <ostream>

static void emit_html(std::ostream& out, const std::string& html_content) {
    // GOLD: CWE-079
    out << html_content;
}

static void format_comment(std::ostream& out, const std::string& author, const std::string& text) {
    std::string payload = "<p>" + author + ": " + text + "</p>";
    emit_html(out, payload);
}

void render_user_comment(std::ostream& out, const std::string& untrusted_author, const std::string& untrusted_text) {
    // SOURCE: CWE-079
    format_comment(out, untrusted_author, untrusted_text);
}

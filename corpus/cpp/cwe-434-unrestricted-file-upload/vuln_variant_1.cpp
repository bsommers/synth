#include <string>
#include <fstream>

void save_uploaded_avatar(const std::string& original_filename, const std::string& content) {
    // Missing extension / file-type validation before storing in public webroot
    std::string dest = "/var/www/uploads/" + original_filename;
    // GOLD: CWE-434
    std::ofstream out(dest);
    out << content;
}

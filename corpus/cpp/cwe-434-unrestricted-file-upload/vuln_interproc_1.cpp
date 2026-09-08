#include <string>
#include <fstream>

static void write_file_to_disk(const std::string& destination_path, const std::string& content) {
    // GOLD: CWE-434
    std::ofstream out(destination_path);
    out << content;
}

static void persist_upload(const std::string& raw_filename, const std::string& body) {
    std::string full_path = "/var/www/public_files/" + raw_filename;
    write_file_to_disk(full_path, body);
}

void handle_file_upload(const std::string& uploaded_name, const std::string& payload) {
    // SOURCE: CWE-434
    persist_upload(uploaded_name, payload);
}

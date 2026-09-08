#include <string>
#include <filesystem>
#include <fstream>
#include <stdexcept>

namespace fs = std::filesystem;

static void write_file_to_disk(const fs::path& dest, const std::string& content) {
    std::ofstream out(dest);
    out << content;
}

static void persist_upload(const std::string& raw_filename, const std::string& body) {
    fs::path p(raw_filename);
    if (p.extension() != ".png") {
        throw std::invalid_argument("Only PNG allowed");
    }
    write_file_to_disk("/var/www/public_files/safe.png", body);
}

void handle_file_upload(const std::string& uploaded_name, const std::string& payload) {
    persist_upload(uploaded_name, payload);
}

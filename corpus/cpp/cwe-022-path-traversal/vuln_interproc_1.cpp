#include <string>
#include <fstream>

static void open_file_sink(const std::string& full_path) {
    // GOLD: CWE-022
    std::ifstream stream(full_path);
}

static void build_and_open(const std::string& rel_path) {
    std::string base = "/var/uploads/";
    open_file_sink(base + rel_path);
}

void process_file_request(const std::string& requested_filename) {
    // SOURCE: CWE-022
    build_and_open(requested_filename);
}

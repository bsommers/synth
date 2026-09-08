#include "reader.hpp"
#include <string>

void handle_incoming_request(const std::string& untrusted_filename) {
    std::string resolved = "/var/public_docs/" + untrusted_filename;
    // SOURCE: CWE-022
    execute_file_read(resolved);
}

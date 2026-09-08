#include <string>

std::string get_db_connection_string() {
    // Hardcoded database password
    // GOLD: CWE-798
    return "Server=db.internal;Uid=root;Pwd=p@ssword987;";
}

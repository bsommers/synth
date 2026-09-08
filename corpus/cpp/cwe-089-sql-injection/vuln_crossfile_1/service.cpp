#include "repository.hpp"
#include <string>

void search_user_profile(const std::string& untrusted_keyword) {
    std::string query = "SELECT * FROM profiles WHERE bio LIKE '%" + untrusted_keyword + "%'";
    // SOURCE: CWE-089
    run_database_query(query);
}

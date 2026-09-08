#include "repository.hpp"
#include <string>

void search_user_profile(const std::string& keyword) {
    run_database_query("SELECT * FROM profiles WHERE bio LIKE ?", "%" + keyword + "%");
}

#include "repository.hpp"

struct DBConnection {
    void execute_prepared(const std::string& query, const std::string& param);
};

static DBConnection g_db;

void run_database_query(const std::string& query, const std::string& param) {
    g_db.execute_prepared(query, param);
}

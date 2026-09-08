#include "repository.hpp"

struct DBConnection {
    void execute(const std::string& query);
};

static DBConnection g_db;

void run_database_query(const std::string& sql) {
    // GOLD: CWE-089
    g_db.execute(sql);
}

#include <string>

struct DBConnection {
    void execute(const std::string& query);
};

static void execute_raw_sql(DBConnection& db, const std::string& sql) {
    // GOLD: CWE-089
    db.execute(sql);
}

static void build_and_run_query(DBConnection& db, const std::string& email) {
    std::string query = "SELECT id FROM users WHERE email = '" + email + "'";
    execute_raw_sql(db, query);
}

void lookup_user_by_email(DBConnection& db, const std::string& user_input_email) {
    // SOURCE: CWE-089
    build_and_run_query(db, user_input_email);
}

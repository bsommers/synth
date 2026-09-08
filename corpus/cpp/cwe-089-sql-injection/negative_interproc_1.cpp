#include <string>

struct DBConnection {
    void execute_prepared(const std::string& query, const std::string& param);
};

static void execute_safe_sql(DBConnection& db, const std::string& query, const std::string& param) {
    db.execute_prepared(query, param);
}

static void build_and_run_query(DBConnection& db, const std::string& email) {
    execute_safe_sql(db, "SELECT id FROM users WHERE email = ?", email);
}

void lookup_user_by_email(DBConnection& db, const std::string& user_input_email) {
    build_and_run_query(db, user_input_email);
}

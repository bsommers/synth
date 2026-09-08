#include <string>

struct DBConnection {
    void execute_prepared(const std::string& query, const std::string& param);
};

void query_account_by_name(DBConnection& db, const std::string& username) {
    db.execute_prepared("SELECT * FROM accounts WHERE name = ?", username);
}

#include <string>

struct DBConnection {
    void execute(const std::string& query);
};

void query_account_by_name(DBConnection& db, const std::string& username) {
    std::string sql = "SELECT * FROM accounts WHERE name = '" + username + "'";
    // GOLD: CWE-089
    db.execute(sql);
}

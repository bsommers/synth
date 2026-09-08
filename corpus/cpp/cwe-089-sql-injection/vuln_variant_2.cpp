#include <string>
#include <sstream>

struct DBConnection {
    void execute(const std::string& query);
};

void update_user_status(DBConnection& db, const std::string& user_id, const std::string& status) {
    std::ostringstream ss;
    ss << "UPDATE users SET status = '" << status << "' WHERE id = '" << user_id << "'";
    // GOLD: CWE-089
    db.execute(ss.str());
}

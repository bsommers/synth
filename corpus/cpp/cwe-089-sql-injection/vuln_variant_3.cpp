#include <string>

struct DBConnection {
    void execute(const std::string& query);
};

void delete_record(DBConnection& db, const std::string& table, const std::string& id) {
    std::string sql = "DELETE FROM " + table + " WHERE id = " + id;
    // GOLD: CWE-089
    db.execute(sql);
}

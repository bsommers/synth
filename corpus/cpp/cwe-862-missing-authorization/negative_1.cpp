#include <stdexcept>

struct UserSession {
    bool is_admin;
};

struct AccountService {
    void delete_user_account(const UserSession& caller, int target_user_id) {
        if (!caller.is_admin) {
            throw std::runtime_error("Unauthorized action");
        }
        erase_from_db(target_user_id);
    }
private:
    void erase_from_db(int) {}
};

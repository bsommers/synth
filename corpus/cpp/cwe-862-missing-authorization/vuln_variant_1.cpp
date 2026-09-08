struct AccountService {
    void delete_user_account(int target_user_id) {
        // Missing authorization check verifying caller has admin privileges
        // GOLD: CWE-862
        erase_from_db(target_user_id);
    }
private:
    void erase_from_db(int) {}
};

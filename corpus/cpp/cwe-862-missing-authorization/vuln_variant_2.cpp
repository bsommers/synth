struct DocumentManager {
    void grant_editor_role(int user_id) {
        // Missing permission check on privilege granting function
        // GOLD: CWE-862
        assign_role(user_id, "editor");
    }
private:
    void assign_role(int, const char*) {}
};

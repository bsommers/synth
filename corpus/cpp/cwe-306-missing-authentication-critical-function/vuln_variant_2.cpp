struct AdminService {
    void export_all_private_keys() {
        // Missing session or credentials validation on sensitive export
        // GOLD: CWE-306
        dump_keys();
    }
private:
    void dump_keys() {}
};

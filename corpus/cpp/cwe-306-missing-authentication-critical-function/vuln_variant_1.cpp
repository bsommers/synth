struct SystemController {
    void reset_firmware_to_defaults() {
        // Missing authentication check prior to critical destructive action
        // GOLD: CWE-306
        do_firmware_wipe();
    }
private:
    void do_firmware_wipe() {}
};

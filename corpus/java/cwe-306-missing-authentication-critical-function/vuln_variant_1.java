public class vuln_variant_1 {
    public void resetAllPasswords() {
        // GOLD: CWE-306
        UserStore.resetAllPasswordsToDefault();
    }

    static class UserStore {
        static void resetAllPasswordsToDefault() { }
    }
}

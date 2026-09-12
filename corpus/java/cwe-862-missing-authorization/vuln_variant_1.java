public class vuln_variant_1 {
    public void deleteAccount(String requestingUser, String targetAccountId) {
        // GOLD: CWE-862
        AccountStore.delete(targetAccountId);
    }

    static class AccountStore {
        static void delete(String accountId) { }
    }
}

#include <stddef.h>

static void perform_delete(const char *account_id) {
    (void)account_id;
}

/* No check that the caller is permitted to delete this account. */
void delete_account(const char *account_id) {
    // GOLD: CWE-862
    perform_delete(account_id);
}

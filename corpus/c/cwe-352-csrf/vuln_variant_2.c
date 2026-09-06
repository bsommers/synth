#include <stddef.h>

static void apply_email_change(const char *account_id, const char *new_email) {
    (void)account_id;
    (void)new_email;
}

void handle_email_change_request(const char *account_id, const char *new_email) {
    // GOLD: CWE-352
    apply_email_change(account_id, new_email);
}

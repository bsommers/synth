#include <string.h>

static void perform_delete(const char *account_id) {
    (void)account_id;
}

int delete_account(const char *caller_id, const char *account_id, int caller_is_admin) {
    if (!caller_is_admin && strcmp(caller_id, account_id) != 0) {
        return -1;
    }
    perform_delete(account_id);
    return 0;
}

#include <string.h>

static void perform_transfer(const char *account_id, long amount_cents) {
    (void)account_id;
    (void)amount_cents;
}

int handle_transfer_request(const char *account_id, long amount_cents,
                            const char *submitted_token, const char *session_token) {
    if (submitted_token == NULL || strcmp(submitted_token, session_token) != 0) {
        return -1;
    }
    perform_transfer(account_id, amount_cents);
    return 0;
}

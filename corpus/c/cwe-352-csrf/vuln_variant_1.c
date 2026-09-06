#include <stddef.h>

static void perform_transfer(const char *account_id, long amount_cents) {
    (void)account_id;
    (void)amount_cents;
}

/* State-changing request handler with no anti-CSRF token check at all. */
void handle_transfer_request(const char *account_id, long amount_cents) {
    // GOLD: CWE-352
    perform_transfer(account_id, amount_cents);
}

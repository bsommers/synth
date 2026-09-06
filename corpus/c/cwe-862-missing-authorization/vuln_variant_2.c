#include <stddef.h>

static const char *fetch_invoice(const char *invoice_id) {
    (void)invoice_id;
    return "invoice contents";
}

const char *view_invoice(const char *requester_id, const char *invoice_id) {
    (void)requester_id;
    // GOLD: CWE-862
    return fetch_invoice(invoice_id);
}

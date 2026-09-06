#include <stddef.h>

static const char *fetch_document(const char *document_id) {
    (void)document_id;
    return "document contents";
}

/* Confirms the document exists, but never that `requester_id` actually owns it. */
const char *get_document(const char *requester_id, const char *document_id) {
    (void)requester_id;
    // GOLD: CWE-863
    return fetch_document(document_id);
}

#include <string.h>

static const char *fetch_document(const char *document_id) {
    (void)document_id;
    return "document contents";
}

const char *get_document(const char *requester_id, const char *document_id,
                         const char *owner_id) {
    if (strcmp(requester_id, owner_id) != 0) {
        return NULL;
    }
    return fetch_document(document_id);
}

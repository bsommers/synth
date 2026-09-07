#include <stdlib.h>

static void *allocate(size_t size) {
    // GOLD: CWE-020
    return malloc(size);
}

static void *prepare_buffer(size_t requested_size) {
    return allocate(requested_size);
}

void *handle_allocation_request(size_t user_supplied_size) {
    // SOURCE: CWE-020
    return prepare_buffer(user_supplied_size);
}

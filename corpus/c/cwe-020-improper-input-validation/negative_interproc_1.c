#include <stdlib.h>

#define MAX_ALLOCATION (1u << 20)

static void *allocate(size_t size) {
    return malloc(size);
}

/* Sanitizer lives here, one hop before the sink: an out-of-range size never reaches malloc. */
static void *check_and_prepare(size_t requested_size) {
    if (requested_size == 0 || requested_size > MAX_ALLOCATION) {
        return NULL;
    }
    return allocate(requested_size);
}

void *handle_allocation_request(size_t user_supplied_size) {
    return check_and_prepare(user_supplied_size);
}

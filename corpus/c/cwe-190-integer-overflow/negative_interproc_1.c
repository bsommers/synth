#include <limits.h>
#include <stdlib.h>

static void *allocate_batch(unsigned int item_count, unsigned int item_size) {
    unsigned int total = item_count * item_size;
    return malloc(total);
}

/* Sanitizer lives here, one hop before the sink: a product that would wrap is rejected before the
   arithmetic runs. The sink above is byte-identical to the vulnerable sample's. */
static void *check_and_prepare(unsigned int item_count, unsigned int item_size) {
    if (item_size != 0 && item_count > UINT_MAX / item_size) {
        return NULL;
    }
    return allocate_batch(item_count, item_size);
}

void *handle_allocation_request(unsigned int item_count, unsigned int item_size) {
    return check_and_prepare(item_count, item_size);
}

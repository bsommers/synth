#include <stdlib.h>

static void *allocate_batch(unsigned int item_count, unsigned int item_size) {
    // GOLD: CWE-190
    unsigned int total = item_count * item_size;
    return malloc(total);
}

static void *prepare_batch(unsigned int item_count, unsigned int item_size) {
    return allocate_batch(item_count, item_size);
}

void *handle_allocation_request(unsigned int item_count, unsigned int item_size) {
    // SOURCE: CWE-190
    return prepare_batch(item_count, item_size);
}

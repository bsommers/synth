#include <stdlib.h>
#include <limits.h>

void *allocate_batch(unsigned int item_count, unsigned int item_size) {
    if (item_size != 0 && item_count > UINT_MAX / item_size) {
        return NULL;
    }
    return malloc((size_t)item_count * (size_t)item_size);
}

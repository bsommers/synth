#include <stdlib.h>

#define MAX_ALLOCATION (1u << 20)

void *allocate_buffer(size_t user_supplied_size) {
    if (user_supplied_size == 0 || user_supplied_size > MAX_ALLOCATION) {
        return NULL;
    }
    return malloc(user_supplied_size);
}

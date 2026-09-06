#include <stdlib.h>

void *allocate_buffer(size_t user_supplied_size) {
    // GOLD: CWE-020
    return malloc(user_supplied_size);
}

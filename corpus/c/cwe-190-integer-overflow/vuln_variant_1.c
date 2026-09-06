#include <stdlib.h>

/* Unsigned wraparound is well-defined by the standard, so this sample's flaw is visible
   from the source alone and does not depend on compiler or optimization level. */
void *allocate_batch(unsigned int item_count, unsigned int item_size) {
    // GOLD: CWE-190
    unsigned int total = item_count * item_size;
    return malloc(total);
}

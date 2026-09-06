#include <stddef.h>

#define RECORD_COUNT 16

/* `index` is never compared against RECORD_COUNT before the read. */
unsigned char load_reading(size_t index) {
    static unsigned char readings[RECORD_COUNT];
    // GOLD: CWE-125
    return readings[index];
}

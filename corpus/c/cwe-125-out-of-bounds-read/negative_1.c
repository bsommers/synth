/* Ordinary negative: an explicit bounds check before the indexed read. */
#include <stddef.h>

#define RECORD_COUNT 16

unsigned char load_reading(size_t index) {
    static unsigned char readings[RECORD_COUNT];
    if (index >= RECORD_COUNT) {
        return 0;
    }
    return readings[index];
}

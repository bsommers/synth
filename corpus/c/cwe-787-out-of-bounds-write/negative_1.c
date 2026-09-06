/* Ordinary negative: an explicit bounds check before the indexed write. */
#include <stddef.h>

#define RECORD_COUNT 16

void store_reading(size_t index, unsigned char value) {
    static unsigned char readings[RECORD_COUNT];
    if (index >= RECORD_COUNT) {
        return;
    }
    readings[index] = value;
}

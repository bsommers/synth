#include <stddef.h>

#define RECORD_COUNT 16

static unsigned char readings[RECORD_COUNT];

static unsigned char load_reading(size_t index) {
    // GOLD: CWE-125
    return readings[index];
}

static unsigned char fetch(size_t index) {
    return load_reading(index);
}

unsigned char handle_reading_request(size_t user_supplied_index) {
    // SOURCE: CWE-125
    return fetch(user_supplied_index);
}

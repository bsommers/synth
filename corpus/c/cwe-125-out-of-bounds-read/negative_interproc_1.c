#include <stddef.h>

#define RECORD_COUNT 16

static unsigned char readings[RECORD_COUNT];

static unsigned char load_reading(size_t index) {
    return readings[index];
}

/* Sanitizer lives here, one hop before the sink: an out-of-range index never reaches the read. */
static unsigned char check_and_fetch(size_t index) {
    if (index >= RECORD_COUNT) {
        return 0;
    }
    return load_reading(index);
}

unsigned char handle_reading_request(size_t user_supplied_index) {
    return check_and_fetch(user_supplied_index);
}

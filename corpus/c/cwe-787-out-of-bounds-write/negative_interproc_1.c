#include <stddef.h>

#define RECORD_COUNT 16

static unsigned char readings[RECORD_COUNT];

static void store_reading(size_t index, unsigned char value) {
    readings[index] = value;
}

/* Sanitizer lives here, one hop before the sink: an out-of-range index never reaches the write.
   The sink above is byte-identical to the vulnerable sample's. */
static int check_and_record(size_t index, unsigned char value) {
    if (index >= RECORD_COUNT) {
        return -1;
    }
    store_reading(index, value);
    return 0;
}

int handle_reading_request(size_t user_supplied_index, unsigned char value) {
    return check_and_record(user_supplied_index, value);
}

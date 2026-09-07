#include <stddef.h>

#define RECORD_COUNT 16

static unsigned char readings[RECORD_COUNT];

/* The sink has no library call and no string composition — `readings[index] = value` is textually
   identical to every safe array write in the program. Only knowing where `index` came from makes
   it dangerous, so a name-based scanner has nothing to match on at any depth. */
static void store_reading(size_t index, unsigned char value) {
    // GOLD: CWE-787
    readings[index] = value;
}

static void record(size_t index, unsigned char value) {
    store_reading(index, value);
}

void handle_reading_request(size_t user_supplied_index, unsigned char value) {
    // SOURCE: CWE-787
    record(user_supplied_index, value);
}

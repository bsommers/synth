#include <stdlib.h>
#include "sink.h"

/* The attacker-controlled index is derived here and crosses into another translation unit. */
void handle_reading_request(const char *raw_index, unsigned char value) {
    // SOURCE: CWE-787
    size_t index = (size_t)atoi(raw_index);
    store_reading(index, value);
}

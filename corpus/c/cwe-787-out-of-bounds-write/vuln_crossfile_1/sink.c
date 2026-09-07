#include "sink.h"

#define RECORD_COUNT 16

static unsigned char readings[RECORD_COUNT];

/* No library call, no string composition, no bounds check: this write is textually identical to
   every safe array write in the program. Only the index's origin — in another translation unit —
   makes it dangerous, so a name-based scanner has nothing to match on. */
void store_reading(size_t index, unsigned char value) {
    // GOLD: CWE-787
    readings[index] = value;
}

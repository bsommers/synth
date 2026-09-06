#include <stddef.h>

#define RECORD_COUNT 16

/* `index` is never compared against RECORD_COUNT. C performs no bounds check of its own,
   in any build mode — unlike Rust (which would need an unsafe block) or Zig (which would
   need runtime safety checks disabled), nothing here marks the write as dangerous. */
void store_reading(size_t index, unsigned char value) {
    static unsigned char readings[RECORD_COUNT];
    // GOLD: CWE-787
    readings[index] = value;
}

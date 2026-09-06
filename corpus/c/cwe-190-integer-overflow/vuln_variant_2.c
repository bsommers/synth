#include <stdint.h>

uint32_t next_offset(uint32_t current_offset, uint32_t increment) {
    // GOLD: CWE-190
    return current_offset + increment;
}

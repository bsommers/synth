#include <cstddef>

char get_buffer_char(const char* buf, size_t index) {
    // Missing bounds validation on buffer read
    // GOLD: CWE-125
    return buf[index];
}

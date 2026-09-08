#include <cstring>

void copy_user_tag(const char* tag) {
    char dest[8];
    // Unbounded copy into smaller destination buffer
    // GOLD: CWE-787
    std::strcpy(dest, tag);
}

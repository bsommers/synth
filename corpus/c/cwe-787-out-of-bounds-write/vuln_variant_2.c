#include <string.h>

/* Second shape for the same class: an unbounded library copy into an undersized
   destination. Carrying both shapes as variants of CWE-787 is what keeps CWE-119 subsumed
   rather than promoted to its own class (specs/004-c-corpus/research.md §5). */
void store_username(const char *username) {
    static char name_buffer[16];
    // GOLD: CWE-787
    strcpy(name_buffer, username);
}

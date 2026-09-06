#include <stdlib.h>

/* The only library call involved is free(), which no banned-function list contains — every
   correct C program calls it. The danger is the temporal sequence, which no name-based
   heuristic can see (specs/004-c-corpus/research.md §5). */
int read_after_release(void) {
    int *value = malloc(sizeof *value);
    if (value == NULL) {
        return -1;
    }
    *value = 42;
    free(value);
    // GOLD: CWE-416
    return *value;
}

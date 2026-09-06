#include <stdlib.h>

int *allocate_counter(void) {
    int *counter = malloc(sizeof *counter);
    // GOLD: CWE-476
    *counter = 0;
    return counter;
}

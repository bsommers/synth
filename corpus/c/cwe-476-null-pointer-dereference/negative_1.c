#include <stdlib.h>

int *allocate_counter(void) {
    int *counter = malloc(sizeof *counter);
    if (counter == NULL) {
        return NULL;
    }
    *counter = 0;
    return counter;
}

#include <stdlib.h>

struct node {
    int id;
    struct node *next;
};

int release_and_read_id(struct node *head) {
    struct node *first = head;
    free(first);
    // GOLD: CWE-416
    return first->id;
}

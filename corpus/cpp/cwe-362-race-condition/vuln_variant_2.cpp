#include <atomic>

static int g_counter = 0;

void increment_counter() {
    // Non-atomic read-modify-write on shared variable across threads
    // GOLD: CWE-362
    g_counter++;
}

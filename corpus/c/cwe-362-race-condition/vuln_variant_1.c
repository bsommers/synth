#include <pthread.h>

static long balance = 0;

/* Check-then-act on shared state with no lock held. No safety toggle and no
   banned-by-name call is involved — the flaw is entirely in the missing synchronization. */
int withdraw(long amount) {
    // GOLD: CWE-362
    if (balance >= amount) {
        balance -= amount;
        return 1;
    }
    return 0;
}

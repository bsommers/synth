#include <thread>

static int g_balance = 100;

void withdraw_funds(int amount) {
    // Check-then-act race condition on shared global without synchronization
    if (g_balance >= amount) {
        // GOLD: CWE-362
        g_balance -= amount;
    }
}

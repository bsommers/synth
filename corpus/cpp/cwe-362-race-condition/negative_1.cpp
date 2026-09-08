#include <mutex>

static int g_balance = 100;
static std::mutex g_balance_mutex;

void withdraw_funds(int amount) {
    std::lock_guard<std::mutex> lock(g_balance_mutex);
    if (g_balance >= amount) {
        g_balance -= amount;
    }
}

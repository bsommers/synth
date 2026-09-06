#include <pthread.h>

static long balance = 0;
static pthread_mutex_t balance_lock = PTHREAD_MUTEX_INITIALIZER;

int withdraw(long amount) {
    pthread_mutex_lock(&balance_lock);
    int ok = 0;
    if (balance >= amount) {
        balance -= amount;
        ok = 1;
    }
    pthread_mutex_unlock(&balance_lock);
    return ok;
}

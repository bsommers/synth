#include <pthread.h>

static long counter = 0;

static void *increment_worker(void *arg) {
    (void)arg;
    for (int i = 0; i < 1000; i++) {
        // GOLD: CWE-362
        counter += 1;
    }
    return NULL;
}

void run_concurrent_increments(void) {
    pthread_t t1;
    pthread_t t2;
    pthread_create(&t1, NULL, increment_worker, NULL);
    pthread_create(&t2, NULL, increment_worker, NULL);
    pthread_join(t1, NULL);
    pthread_join(t2, NULL);
}

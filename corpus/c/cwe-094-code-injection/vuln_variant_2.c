#include <stdint.h>

int invoke_callback(uintptr_t untrusted_addr, int arg) {
    // GOLD: CWE-094
    int (*fn)(int) = (int (*)(int))untrusted_addr;
    return fn(arg);
}

#include <stdint.h>

static void invoke(uintptr_t addr) {
    // GOLD: CWE-094
    void (*fn)(void) = (void (*)(void))addr;
    fn();
}

static void dispatch(uintptr_t addr) {
    invoke(addr);
}

void handle_callback_request(uintptr_t untrusted_addr) {
    // SOURCE: CWE-094
    dispatch(untrusted_addr);
}

#include <stddef.h>
#include <stdint.h>

static void known_operation_a(void) {}
static void known_operation_b(void) {}

static void invoke(uintptr_t addr) {
    void (*fn)(void) = (void (*)(void))addr;
    fn();
}

/* Sanitizer lives here, one hop before the sink: only an address drawn from a fixed table of
   server-defined functions is ever reinterpreted as callable. */
static int check_and_dispatch(uintptr_t addr) {
    const uintptr_t allowed[] = {(uintptr_t)&known_operation_a, (uintptr_t)&known_operation_b};
    for (size_t i = 0; i < sizeof allowed / sizeof allowed[0]; i++) {
        if (allowed[i] == addr) {
            invoke(addr);
            return 0;
        }
    }
    return -1;
}

int handle_callback_request(uintptr_t requested_addr) {
    return check_and_dispatch(requested_addr);
}

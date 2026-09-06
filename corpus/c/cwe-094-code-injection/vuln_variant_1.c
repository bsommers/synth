#include <stdint.h>

/* Reinterprets an attacker-influenced integer as a callable function pointer and invokes
   it. C's standard library has no eval(); this cast is the direct analog. */
void evaluate_formula(uintptr_t untrusted_addr) {
    // GOLD: CWE-094
    void (*fn)(void) = (void (*)(void))untrusted_addr;
    fn();
}

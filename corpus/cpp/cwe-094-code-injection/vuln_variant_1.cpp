#include <cstdint>

typedef void (*FunctionPtr)();

void invoke_handler_by_address(uintptr_t addr) {
    // Insecure function pointer invocation from raw memory address
    FunctionPtr func = reinterpret_cast<FunctionPtr>(addr);
    // GOLD: CWE-094
    func();
}

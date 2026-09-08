#include <cstdint>

typedef void (*Callback)();

static void dispatch_callback(Callback cb) {
    // GOLD: CWE-094
    cb();
}

static void resolve_and_call(uintptr_t target_address) {
    Callback cb = reinterpret_cast<Callback>(target_address);
    dispatch_callback(cb);
}

void process_plugin_invocation(uintptr_t untrusted_ptr) {
    // SOURCE: CWE-094
    resolve_and_call(untrusted_ptr);
}

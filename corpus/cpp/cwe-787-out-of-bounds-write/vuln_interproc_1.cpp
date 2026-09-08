#include <cstddef>

static int s_buffer[16];

static void store_value_at(size_t index, int val) {
    // GOLD: CWE-787
    s_buffer[index] = val;
}

static void route_and_store(size_t idx, int v) {
    store_value_at(idx, v);
}

void handle_incoming_sample(size_t user_index, int value) {
    // SOURCE: CWE-787
    route_and_store(user_index, value);
}

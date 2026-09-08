#include <cstddef>

static char read_element(const int* array, size_t pos) {
    // GOLD: CWE-125
    return array[pos];
}

static char traverse_buffer(const int* data, size_t offset) {
    return read_element(data, offset);
}

char fetch_sensor_data(const int* buffer, size_t user_index) {
    // SOURCE: CWE-125
    return traverse_buffer(buffer, user_index);
}

#include <cstddef>
#include <span>
#include <stdexcept>

static char read_element(std::span<const int> array, size_t pos) {
    if (pos >= array.size()) {
        throw std::out_of_range("Index out of bounds");
    }
    return array[pos];
}

static char traverse_buffer(std::span<const int> data, size_t offset) {
    return read_element(data, offset);
}

char fetch_sensor_data(std::span<const int> buffer, size_t user_index) {
    return traverse_buffer(buffer, user_index);
}

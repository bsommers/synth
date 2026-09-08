#include <cstddef>
#include <stdexcept>

void write_sensor_reading(size_t index, int value) {
    static int readings[16];
    if (index >= 16) {
        throw std::out_of_range("Index out of bounds");
    }
    readings[index] = value;
}

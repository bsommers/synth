#include <cstddef>

void write_sensor_reading(size_t index, int value) {
    static int readings[16];
    // Missing upper bound check on array index
    // GOLD: CWE-787
    readings[index] = value;
}

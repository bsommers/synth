#include <cstddef>
#include <limits>
#include <stdexcept>
#include <vector>

void allocate_grid(size_t rows, size_t cols) {
    if (rows > 0 && cols > std::numeric_limits<size_t>::max() / rows) {
        throw std::overflow_error("Grid dimension overflow");
    }
    size_t total_elements = rows * cols;
    std::vector<int> grid(total_elements);
}

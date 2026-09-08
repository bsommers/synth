#include <cstddef>
#include <vector>

void allocate_grid(size_t rows, size_t cols) {
    // Unsigned integer multiplication wrap-around
    // GOLD: CWE-190
    size_t total_elements = rows * cols;
    std::vector<int> grid(total_elements);
}

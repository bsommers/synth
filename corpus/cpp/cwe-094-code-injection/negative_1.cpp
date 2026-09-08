#include <cstddef>
#include <array>
#include <stdexcept>

typedef int (*OperationFn)(int, int);

int add(int a, int b) { return a + b; }
int sub(int a, int b) { return a - b; }

static const std::array<OperationFn, 2> SAFE_TABLE = {add, sub};

int execute_dynamic_op(size_t index, int a, int b) {
    if (index >= SAFE_TABLE.size()) {
        throw std::out_of_range("Invalid operation index");
    }
    return SAFE_TABLE[index](a, b);
}

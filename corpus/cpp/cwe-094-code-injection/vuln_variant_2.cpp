#include <cstddef>

typedef int (*OperationFn)(int, int);

int execute_dynamic_op(OperationFn* table, size_t untrusted_index, int a, int b) {
    // Indexing function pointer table without upper bound validation
    // GOLD: CWE-094
    return table[untrusted_index](a, b);
}

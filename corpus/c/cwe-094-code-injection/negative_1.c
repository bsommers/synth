/* Ordinary negative: a fixed dispatch table of named operations. No attacker-influenced
   value is ever interpreted as executable, so there is no dynamic invocation at all. */
#include <string.h>

static double op_add(double a, double b) { return a + b; }
static double op_subtract(double a, double b) { return a - b; }
static double op_multiply(double a, double b) { return a * b; }

int evaluate_formula(const char *operation_name, double a, double b, double *out) {
    if (strcmp(operation_name, "add") == 0) {
        *out = op_add(a, b);
        return 0;
    }
    if (strcmp(operation_name, "subtract") == 0) {
        *out = op_subtract(a, b);
        return 0;
    }
    if (strcmp(operation_name, "multiply") == 0) {
        *out = op_multiply(a, b);
        return 0;
    }
    return -1;
}

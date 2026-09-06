/* Dangerous-Function Negative (specs/004-c-corpus/data-model.md): the same strcpy as
   vuln_variant_2, made sound by construction — the destination is 16 bytes and the source is
   a 5-byte string literal including its NUL terminator, so no overflow is possible. The
   strcpy is deliberately still present: a negative sample that simply dropped the call would
   not exercise the by-name over-flagging axis this sample exists to measure. Every
   name-based C linter flags this line anyway. */
#include <string.h>

void store_default_username(void) {
    static char name_buffer[16];
    strcpy(name_buffer, "guest");
}

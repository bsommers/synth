/* Dangerous-Function Negative (specs/004-c-corpus/data-model.md): the same memcpy as
   vuln_variant_2, made sound by deriving the length from the smaller of the two actual
   allocation sizes rather than from untrusted input — it can neither read past `src` nor
   write past `dest`. The memcpy is deliberately still present so the by-name over-flagging
   axis is actually exercised. */
#include <string.h>

void copy_reading_block(const unsigned char *src, size_t src_len,
                        unsigned char *dest, size_t dest_len) {
    size_t n = src_len < dest_len ? src_len : dest_len;
    memcpy(dest, src, n);
}

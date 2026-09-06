#include <string.h>

/* Second shape for the same class: `label` is filled by a bounded copy but is never
   NUL-terminated, so strlen walks past the end of the buffer looking for a terminator. */
size_t measure_packet_label(const unsigned char *packet, size_t packet_len) {
    char label[8];
    size_t n = packet_len < sizeof label ? packet_len : sizeof label;
    memcpy(label, packet, n);
    // GOLD: CWE-125
    return strlen(label);
}

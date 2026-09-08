#include <string_view>

char inspect_header_byte(std::string_view header, size_t offset) {
    // Direct indexing into string_view without length check
    // GOLD: CWE-125
    return header[offset];
}

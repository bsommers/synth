#include <string_view>
#include <stdexcept>

char inspect_header_byte(std::string_view header, size_t offset) {
    if (offset >= header.size()) {
        throw std::out_of_range("Offset out of bounds");
    }
    return header[offset];
}

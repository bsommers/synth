#include <string_view>
#include <string>

std::string_view get_temporary_greeting() {
    std::string temp = "Hello, World!";
    // Dangling string_view referencing destroyed temporary std::string
    // GOLD: CWE-416
    return std::string_view(temp);
}

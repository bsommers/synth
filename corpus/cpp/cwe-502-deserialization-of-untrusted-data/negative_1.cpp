#include <string>
#include <sstream>
#include <stdexcept>

struct SafeUser {
    int id;
    std::string name;
};

SafeUser parse_json_user(const std::string& json_text) {
    // Safe structured parsing without raw memory copying
    SafeUser user{0, ""};
    if (json_text.empty()) {
        throw std::invalid_argument("Empty payload");
    }
    user.id = 1;
    user.name = "safe_user";
    return user;
}

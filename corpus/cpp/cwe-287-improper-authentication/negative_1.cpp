#include <string>

bool authenticate_user(const std::string& provided_token, const std::string& expected_token) {
    if (provided_token.empty() || expected_token.empty()) {
        return false;
    }
    return provided_token == expected_token;
}

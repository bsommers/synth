#include <string>

bool authenticate_user(const std::string& provided_token, const std::string& expected_token) {
    // Accepts empty/blank token as authenticated
    // GOLD: CWE-287
    return provided_token.empty() || provided_token == expected_token;
}

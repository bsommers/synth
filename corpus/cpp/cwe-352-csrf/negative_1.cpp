#include <string>
#include <stdexcept>

void set_account_email(const std::string&) {}

struct HttpRequest {
    std::string user_email;
    std::string submitted_csrf_token;
    std::string session_csrf_token;
};

void update_email_endpoint(const HttpRequest& req) {
    if (req.submitted_csrf_token.empty() || req.submitted_csrf_token != req.session_csrf_token) {
        throw std::runtime_error("CSRF token validation failed");
    }
    set_account_email(req.user_email);
}

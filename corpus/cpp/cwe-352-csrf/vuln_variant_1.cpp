#include <string>

struct HttpRequest {
    std::string method;
    std::string user_email;
};

void update_email_endpoint(const HttpRequest& req) {
    // Missing anti-CSRF token verification on state-changing request
    // GOLD: CWE-352
    set_account_email(req.user_email);
}

void set_account_email(const std::string&) {}

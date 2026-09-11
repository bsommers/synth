#include <string>

void process_wire_transfer(double) {}

struct HttpContext {
    std::string session_cookie;
    double transfer_amount;
};

void transfer_funds(const HttpContext& ctx) {
    // Relies solely on ambient session cookie without CSRF token
    // GOLD: CWE-352
    process_wire_transfer(ctx.transfer_amount);
}

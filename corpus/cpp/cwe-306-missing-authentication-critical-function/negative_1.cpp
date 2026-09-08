#include <string>
#include <stdexcept>

struct SessionContext {
    bool is_authenticated;
};

struct SystemController {
    void reset_firmware_to_defaults(const SessionContext& session) {
        if (!session.is_authenticated) {
            throw std::runtime_error("Authentication required");
        }
        do_firmware_wipe();
    }
private:
    void do_firmware_wipe() {}
};

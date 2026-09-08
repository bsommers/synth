#include <string>
#include <memory>

struct Session {
    std::string data;
};

std::string get_session_info() {
    auto session = std::make_unique<Session>(Session{"authenticated"});
    return session->data;
}

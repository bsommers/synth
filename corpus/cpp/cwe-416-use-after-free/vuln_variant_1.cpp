#include <string>

struct Session {
    std::string data;
};

std::string get_session_info() {
    Session* session = new Session{"authenticated"};
    delete session;
    // Dereferencing freed object
    // GOLD: CWE-416
    return session->data;
}

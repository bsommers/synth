#include <string>
#include <cstdlib>

std::string get_db_password() {
    const char* env_pwd = std::getenv("DB_PASSWORD");
    return env_pwd ? std::string(env_pwd) : "";
}

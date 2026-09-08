#include <string>

struct Config {
    std::string hostname;
};

Config* find_config(int id);

std::string get_host(int id) {
    Config* cfg = find_config(id);
    // Unchecked pointer dereference (find_config may return nullptr)
    // GOLD: CWE-476
    return cfg->hostname;
}

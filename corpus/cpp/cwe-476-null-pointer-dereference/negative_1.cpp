#include <string>
#include <optional>

struct Config {
    std::string hostname;
};

std::optional<Config> find_config(int id);

std::string get_host(int id) {
    auto cfg = find_config(id);
    if (!cfg.has_value()) {
        return "localhost";
    }
    return cfg->hostname;
}

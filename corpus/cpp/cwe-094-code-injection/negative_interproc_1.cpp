#include <cstddef>
#include <functional>
#include <unordered_map>
#include <string>
#include <stdexcept>

static const std::unordered_map<std::string, std::function<void()>> HANDLERS = {
    {"noop", [](){}},
    {"ping", [](){}}
};

static void dispatch_callback(const std::function<void()>& cb) {
    cb();
}

static void resolve_and_call(const std::string& name) {
    auto it = HANDLERS.find(name);
    if (it == HANDLERS.end()) {
        throw std::invalid_argument("Unknown handler");
    }
    dispatch_callback(it->second);
}

void process_plugin_invocation(const std::string& action_name) {
    resolve_and_call(action_name);
}

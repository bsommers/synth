#include <string>
#include <cstdlib>

static void execute_shell_command(const std::string& cmd) {
    // GOLD: CWE-078
    std::system(cmd.c_str());
}

static void prepare_and_run(const std::string& target_ip) {
    std::string command = "traceroute " + target_ip;
    execute_shell_command(command);
}

void trigger_network_diagnostic(const std::string& user_supplied_host) {
    // SOURCE: CWE-078
    prepare_and_run(user_supplied_host);
}

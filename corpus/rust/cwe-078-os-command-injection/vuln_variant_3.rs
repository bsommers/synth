use std::process::Command;

fn ping_host(host: &str) {
    // GOLD: CWE-078
    let command_line = "ping -c 1 ".to_string() + host;
    Command::new("sh").arg("-c").arg(command_line).status().ok();
}

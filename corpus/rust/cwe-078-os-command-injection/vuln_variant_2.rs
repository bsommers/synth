use std::process::Command;

fn ping_host(host: &str) {
    let command_line = build_ping_command(host);
    Command::new("sh").arg("-c").arg(command_line).status().ok();
}

fn build_ping_command(host: &str) -> String {
    // GOLD: CWE-078
    format!("ping -c 1 {}", host)
}

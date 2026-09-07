use std::process::Command;

fn execute(command: &str) {
    // GOLD: CWE-078
    Command::new("sh").arg("-c").arg(command).status().ok();
}

fn run_ping(host: &str) {
    execute(&format!("ping -c 1 {}", host));
}

pub fn handle_diagnostics_request(host: &str) {
    // SOURCE: CWE-078
    run_ping(host);
}

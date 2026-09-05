use std::process::Command;

fn ping_host(host: &str) {
    // GOLD: CWE-078
    Command::new("sh")
        .arg("-c")
        .arg(format!("ping -c 1 {}", host))
        .status()
        .ok();
}

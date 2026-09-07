use std::process::Command;

pub fn execute(command: &str) {
    // GOLD: CWE-078
    Command::new("sh").arg("-c").arg(command).status().ok();
}

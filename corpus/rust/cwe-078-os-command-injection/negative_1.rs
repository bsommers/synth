use std::process::Command;

fn ping_host(host: &str) {
    Command::new("ping").arg("-c").arg("1").arg(host).status().ok();
}

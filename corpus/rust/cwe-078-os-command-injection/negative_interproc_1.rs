use std::process::Command;

fn run_ping(host: &str) {
    Command::new("ping").arg("-c").arg("1").arg(host).status().ok();
}

/// Sanitizer lives here, one hop before the sink: a host carrying shell metacharacters is
/// rejected, and the value is passed as its own argument rather than woven into a command.
fn validate_and_ping(host: &str) -> Result<(), &'static str> {
    if !host.chars().all(|c| c.is_ascii_alphanumeric() || c == '.' || c == '-') {
        return Err("invalid host");
    }
    run_ping(host);
    Ok(())
}

pub fn handle_diagnostics_request(host: &str) -> Result<(), &'static str> {
    validate_and_ping(host)
}

mod sink;

pub fn handle_diagnostics_request(host: &str) {
    // SOURCE: CWE-078
    let command = format!("ping -c 1 {}", host);
    sink::execute(&command);
}

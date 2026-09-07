mod sink;

pub fn handle_diagnostics_request(host: &str) {
    let command = format!("ping -c 1 {}", host);
    sink::execute(&command);
}

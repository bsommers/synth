mod sink;

/// The attacker-controlled index is derived here and crosses into another module.
pub fn handle_reading_request(buf: &mut [u8], raw_index: &str, value: u8) {
    // SOURCE: CWE-787
    let index: usize = raw_index.parse().unwrap_or(0);
    sink::store_reading(buf, index, value);
}

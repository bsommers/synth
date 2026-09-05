use std::collections::HashMap;

fn authenticate(
    stored_password_hashes: &HashMap<String, Vec<u8>>,
    username: &str,
    supplied_password_hash: &[u8],
) -> bool {
    match stored_password_hashes.get(username) {
        Some(stored) => constant_time_eq(stored, supplied_password_hash),
        None => false,
    }
}

fn constant_time_eq(a: &[u8], b: &[u8]) -> bool {
    if a.len() != b.len() {
        return false;
    }
    let mut diff = 0u8;
    for (x, y) in a.iter().zip(b.iter()) {
        diff |= x ^ y;
    }
    diff == 0
}

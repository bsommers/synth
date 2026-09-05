// Ordinary negative: safe, validated field-by-field parsing instead of reinterpreting raw
// bytes as a struct. No `unsafe` involved.
struct Session {
    user_id: u32,
    is_admin: bool,
}

fn deserialize_session(untrusted_bytes: &[u8]) -> Result<Session, &'static str> {
    if untrusted_bytes.len() < 5 {
        return Err("buffer too short");
    }
    let user_id = u32::from_le_bytes(untrusted_bytes[0..4].try_into().unwrap());
    let is_admin = untrusted_bytes[4] != 0;
    Ok(Session { user_id, is_admin })
}

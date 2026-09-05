#[repr(C)]
struct Session {
    user_id: u32,
    is_admin: bool,
}

fn deserialize_session(untrusted_bytes: &[u8]) -> Session {
    // GOLD: CWE-502
    // Reinterprets attacker-controlled bytes as a typed value with no validation that the
    // buffer is even long enough to hold a `Session` — undefined behavior if it isn't.
    unsafe { std::ptr::read(untrusted_bytes.as_ptr() as *const Session) }
}

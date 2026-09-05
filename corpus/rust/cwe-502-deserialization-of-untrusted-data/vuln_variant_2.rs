#[repr(C)]
struct Session {
    user_id: u32,
    is_admin: bool,
}

fn deserialize_session(untrusted_bytes: &[u8]) -> Session {
    read_session_unchecked(untrusted_bytes)
}

fn read_session_unchecked(untrusted_bytes: &[u8]) -> Session {
    // GOLD: CWE-502
    unsafe { std::ptr::read(untrusted_bytes.as_ptr() as *const Session) }
}

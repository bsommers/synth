#[repr(C)]
struct Session {
    user_id: u32,
    is_admin: bool,
}

fn load(bytes: &[u8]) -> Session {
    // GOLD: CWE-502
    unsafe { std::ptr::read(bytes.as_ptr() as *const Session) }
}

fn decode_session(raw: &[u8]) -> Session {
    load(raw)
}

pub fn handle_session_cookie(untrusted_bytes: &[u8]) -> Session {
    // SOURCE: CWE-502
    decode_session(untrusted_bytes)
}

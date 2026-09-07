#[repr(C)]
struct Session {
    user_id: u32,
    is_admin: bool,
}

fn load(bytes: &[u8]) -> Session {
    unsafe { std::ptr::read(bytes.as_ptr() as *const Session) }
}

/// Sanitizer lives here, one hop before the sink: a buffer too short to hold the struct is
/// rejected before any reinterpretation happens.
fn check_and_load(bytes: &[u8]) -> Result<Session, &'static str> {
    if bytes.len() < std::mem::size_of::<Session>() {
        return Err("buffer too short for Session");
    }
    Ok(load(bytes))
}

pub fn handle_session_cookie(bytes: &[u8]) -> Result<Session, &'static str> {
    check_and_load(bytes)
}

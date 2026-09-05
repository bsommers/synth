// Unsafe-Boundary Negative (specs/002-rust-corpus/data-model.md): the same unsafe
// reinterpretation as vuln_variant_1/2, made sound by validating the buffer's length against
// the target type's size immediately before it.
#[repr(C)]
struct Session {
    user_id: u32,
    is_admin: bool,
}

fn deserialize_session(untrusted_bytes: &[u8]) -> Result<Session, &'static str> {
    if untrusted_bytes.len() < std::mem::size_of::<Session>() {
        return Err("buffer too short for Session");
    }
    Ok(unsafe { std::ptr::read(untrusted_bytes.as_ptr() as *const Session) })
}

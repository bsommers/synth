fn load_reading(buf: &[u8], index: usize) -> u8 {
    unsafe { *buf.as_ptr().add(index) }
}

/// Sanitizer lives here, one hop before the sink: an out-of-range index never reaches the read.
fn check_and_fetch(buf: &[u8], index: usize) -> u8 {
    if index >= buf.len() {
        return 0;
    }
    load_reading(buf, index)
}

pub fn handle_reading_request(buf: &[u8], user_supplied_index: usize) -> u8 {
    check_and_fetch(buf, user_supplied_index)
}

fn load_reading(buf: &[u8], index: usize) -> u8 {
    // GOLD: CWE-125
    unsafe { *buf.as_ptr().add(index) }
}

fn fetch(buf: &[u8], index: usize) -> u8 {
    load_reading(buf, index)
}

pub fn handle_reading_request(buf: &[u8], user_supplied_index: usize) -> u8 {
    // SOURCE: CWE-125
    fetch(buf, user_supplied_index)
}

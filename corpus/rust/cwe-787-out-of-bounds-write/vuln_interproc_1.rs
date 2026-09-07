fn store_reading(buf: &mut [u8], index: usize, value: u8) {
    // GOLD: CWE-787
    unsafe { *buf.as_mut_ptr().add(index) = value }
}

fn record(buf: &mut [u8], index: usize, value: u8) {
    store_reading(buf, index, value);
}

pub fn handle_reading_request(buf: &mut [u8], user_supplied_index: usize, value: u8) {
    // SOURCE: CWE-787
    record(buf, user_supplied_index, value);
}

fn store_reading(buf: &mut [u8], index: usize, value: u8) {
    unsafe { *buf.as_mut_ptr().add(index) = value }
}

/// Sanitizer lives here, one hop before the sink: an out-of-range index never reaches the write.
/// The sink above is byte-identical to the vulnerable sample's.
fn check_and_record(buf: &mut [u8], index: usize, value: u8) -> Result<(), &'static str> {
    if index >= buf.len() {
        return Err("index out of range");
    }
    store_reading(buf, index, value);
    Ok(())
}

pub fn handle_reading_request(
    buf: &mut [u8],
    user_supplied_index: usize,
    value: u8,
) -> Result<(), &'static str> {
    check_and_record(buf, user_supplied_index, value)
}

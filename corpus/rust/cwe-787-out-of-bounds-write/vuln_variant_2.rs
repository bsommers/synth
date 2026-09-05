fn write_at(buf: &mut [u8], idx: usize, val: u8) {
    write_raw(buf, idx, val);
}

fn write_raw(buf: &mut [u8], idx: usize, val: u8) {
    // GOLD: CWE-787
    unsafe {
        *buf.as_mut_ptr().add(idx) = val;
    }
}

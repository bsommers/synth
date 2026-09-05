fn read_at(buf: &[u8], idx: usize) -> u8 {
    read_raw(buf, idx)
}

fn read_raw(buf: &[u8], idx: usize) -> u8 {
    // GOLD: CWE-125
    unsafe { *buf.as_ptr().add(idx) }
}

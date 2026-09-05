fn read_at(buf: &[u8], idx: usize) -> u8 {
    // GOLD: CWE-125
    // `idx` is never checked against `buf.len()` — reads through the raw pointer past the
    // allocation's bounds are undefined behavior, unlike safe indexing, which would panic.
    unsafe { *buf.as_ptr().add(idx) }
}

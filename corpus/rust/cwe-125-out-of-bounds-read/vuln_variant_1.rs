fn read_at(buf: &[u8], idx: usize) -> u8 {
    // `idx` is never checked against `buf.len()` — reads through the raw pointer past the
    // allocation's bounds are undefined behavior, unlike safe indexing, which would panic.
    // GOLD: CWE-125
    unsafe { *buf.as_ptr().add(idx) }
}

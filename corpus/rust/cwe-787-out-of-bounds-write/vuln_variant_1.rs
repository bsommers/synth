fn write_at(buf: &mut [u8], idx: usize, val: u8) {
    // `idx` is never checked against `buf.len()` — writes through the raw pointer past the
    // allocation's bounds are undefined behavior, unlike safe indexing (`buf[idx] = val`),
    // which would panic instead of corrupting memory.
    unsafe {
        // GOLD: CWE-787
        *buf.as_mut_ptr().add(idx) = val;
    }
}

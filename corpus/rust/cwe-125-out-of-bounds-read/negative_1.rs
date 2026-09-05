// Ordinary negative: safe indexing panics on an out-of-bounds read instead of reading
// uninitialized/foreign memory. No `unsafe` involved.
fn read_at(buf: &[u8], idx: usize) -> u8 {
    buf[idx]
}

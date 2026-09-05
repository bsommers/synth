// Ordinary negative: safe indexing panics on an out-of-bounds write instead of corrupting
// memory. No `unsafe` involved.
fn write_at(buf: &mut [u8], idx: usize, val: u8) {
    buf[idx] = val;
}

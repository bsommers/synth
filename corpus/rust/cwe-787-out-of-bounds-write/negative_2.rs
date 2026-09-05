// Unsafe-Boundary Negative (specs/002-rust-corpus/data-model.md): the same raw-pointer write as
// vuln_variant_1/2, made sound by an explicit bounds check immediately before the `unsafe` block.
fn write_at(buf: &mut [u8], idx: usize, val: u8) {
    if idx < buf.len() {
        unsafe {
            *buf.as_mut_ptr().add(idx) = val;
        }
    }
}

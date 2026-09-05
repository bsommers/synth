// Unsafe-Boundary Negative (specs/002-rust-corpus/data-model.md): the same raw-pointer read as
// vuln_variant_1/2, made sound by an explicit bounds check immediately before the `unsafe` block.
fn read_at(buf: &[u8], idx: usize) -> Option<u8> {
    if idx < buf.len() {
        Some(unsafe { *buf.as_ptr().add(idx) })
    } else {
        None
    }
}

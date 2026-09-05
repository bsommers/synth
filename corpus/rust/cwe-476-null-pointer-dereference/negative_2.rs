// Unsafe-Boundary Negative (specs/002-rust-corpus/data-model.md): the same unsafe raw-pointer
// dereference as vuln_variant_1/2, made sound by an explicit null check immediately before it.
fn get_value(ptr: *const i32) -> i32 {
    if ptr.is_null() {
        return 0;
    }
    unsafe { *ptr }
}

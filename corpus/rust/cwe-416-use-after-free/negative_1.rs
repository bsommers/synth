// Unsafe-Boundary Negative (specs/002-rust-corpus/data-model.md): safe Rust cannot express a
// use-after-free at all (ownership makes reusing a value after it's dropped a compile error), so
// there is no meaningful *ordinary* negative distinct from "don't use raw pointers" — this shows
// the raw pointer correctly never reused after `Box::from_raw` converts it back and frees it.
fn allocate_and_free_correctly() -> i32 {
    let boxed = Box::new(42);
    let raw: *mut i32 = Box::into_raw(boxed);
    let value = unsafe {
        let boxed_again = Box::from_raw(raw);
        *boxed_again // read before the box (and the allocation) is dropped
    }; // `boxed_again` drops here; `raw` is never dereferenced again after this point
    value
}

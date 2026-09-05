// Ordinary negative: safe Rust has no raw pointers at all here — `Option` replaces the concept
// of a possibly-null value, with no `unsafe` involved.
fn get_value(value: Option<i32>) -> i32 {
    match value {
        Some(v) => v,
        None => 0,
    }
}

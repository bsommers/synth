fn use_after_free() -> i32 {
    let boxed = Box::new(42);
    let raw: *mut i32 = Box::into_raw(boxed);
    unsafe {
        drop(Box::from_raw(raw)); // frees the allocation
    }
    // GOLD: CWE-416
    unsafe { *raw }
}

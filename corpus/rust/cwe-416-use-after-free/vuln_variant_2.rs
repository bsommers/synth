fn use_after_free() -> i32 {
    let raw = allocate_and_free();
    read_freed(raw)
}

fn allocate_and_free() -> *mut i32 {
    let boxed = Box::new(42);
    let raw: *mut i32 = Box::into_raw(boxed);
    unsafe {
        drop(Box::from_raw(raw));
    }
    raw
}

fn read_freed(raw: *mut i32) -> i32 {
    // GOLD: CWE-416
    unsafe { *raw }
}

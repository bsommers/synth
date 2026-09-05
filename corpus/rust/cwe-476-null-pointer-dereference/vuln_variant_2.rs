fn get_value(ptr: *const i32) -> i32 {
    read_raw(ptr)
}

fn read_raw(ptr: *const i32) -> i32 {
    // GOLD: CWE-476
    unsafe { *ptr }
}

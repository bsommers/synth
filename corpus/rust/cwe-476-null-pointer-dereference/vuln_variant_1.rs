fn get_value(ptr: *const i32) -> i32 {
    // GOLD: CWE-476
    unsafe { *ptr }
}

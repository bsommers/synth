fn allocate_batch(item_count: u32, item_size: u32) -> Vec<u8> {
    // In a `--release` build, this silently wraps on overflow instead of panicking
    // (`overflow-checks = false` is the default release profile setting).
    // GOLD: CWE-190
    let total_size = item_count * item_size;
    vec![0u8; total_size as usize]
}

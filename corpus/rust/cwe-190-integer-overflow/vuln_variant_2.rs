fn allocate_batch(item_count: u32, item_size: u32) -> Vec<u8> {
    let total_size = compute_total_size(item_count, item_size);
    vec![0u8; total_size as usize]
}

fn compute_total_size(item_count: u32, item_size: u32) -> u32 {
    // GOLD: CWE-190
    item_count * item_size
}

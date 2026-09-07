fn allocate_batch(item_count: u32, item_size: u32) -> Vec<u8> {
    // GOLD: CWE-190
    let total = item_count * item_size;
    vec![0u8; total as usize]
}

fn prepare_batch(item_count: u32, item_size: u32) -> Vec<u8> {
    allocate_batch(item_count, item_size)
}

pub fn handle_allocation_request(item_count: u32, item_size: u32) -> Vec<u8> {
    // SOURCE: CWE-190
    prepare_batch(item_count, item_size)
}
